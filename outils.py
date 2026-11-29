# -*- coding: utf-8 -*-
"""Fonctions communes : chemins, lecture/écriture des CSV, mise en forme des nombres."""
from __future__ import annotations

import os

import numpy as np
import pandas as pd

RACINE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get("BTC_DATA_DIR", os.path.join(RACINE, "data"))
RAPPORT = os.environ.get("BTC_RAPPORT_DIR", os.path.join(RACINE, "rapport"))

ESP = " "  # espace insécable, pour que les nombres ne soient pas coupés


def chemin(nom: str) -> str:
    return os.path.join(DATA, nom)


def lire(nom: str) -> pd.DataFrame | None:
    """Lit un CSV du dossier data. Renvoie None s'il est absent ou vide."""
    p = chemin(nom)
    if not os.path.exists(p):
        return None
    df = pd.read_csv(p, dtype={"date": str})
    return df if len(df) else None


REVISIONS = "revisions.csv"          # journal des valeurs passées modifiées par une source (29 nov. 2026)
PREMIERE_VUE = "premiere_vue.csv"    # heure de première collecte de chaque ligne (29 nov. 2026)
SANS_JOURNAL = {"derives_instantane.csv", "kraken_contrat.csv"}   # relevés instantanés, réécrits à chaque passage


def _horodatage() -> str:
    t = os.environ.get("BTC_MAINTENANT")             # pour les tests
    return (pd.Timestamp(t, tz="UTC") if t else pd.Timestamp.now(tz="UTC")).strftime("%Y-%m-%dT%H:%M:%SZ")


def _ajouter(nom: str, lignes: list[dict], colonnes: list[str]) -> None:
    if not lignes:
        return
    p = chemin(nom)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    pd.DataFrame(lignes, columns=colonnes).to_csv(p, mode="a", header=not os.path.exists(p), index=False)


def _revisions(nom: str, ancien: pd.DataFrame, nouveau: pd.DataFrame) -> list[dict]:
    """Cellules déjà enregistrées que la nouvelle collecte change. La date la plus récente de l'ancien fichier est
    exclue : elle peut encore se former (journée ou bougie en cours)."""
    communs = ancien.index.intersection(nouveau.index)
    communs = communs[communs < ancien.index.max()] if len(ancien.index) else communs
    out, quand = [], _horodatage()
    for col in [c for c in nouveau.columns if c in ancien.columns]:
        a, b = ancien.loc[communs, col], nouveau.loc[communs, col]
        an, bn = pd.to_numeric(a, errors="coerce"), pd.to_numeric(b, errors="coerce")
        num = an.notna() & bn.notna()
        texte = ~num & a.notna() & b.notna()              # une valeur absente qui devient connue n'est pas une révision
        change = (num & ~np.isclose(an.fillna(0), bn.fillna(0), rtol=1e-9, atol=0)) | \
                 (texte & (a.astype(str) != b.astype(str)))
        for d in communs[change.to_numpy()]:
            out.append({"collecte_utc": quand, "fichier": nom, "date": d, "colonne": col,
                        "ancien": a.loc[d], "nouveau": b.loc[d]})
    return out


def fusionner(nom: str, nouveau: pd.DataFrame, source: str | None = None, combler_seulement: bool = False) -> pd.DataFrame:
    """Ajoute les nouvelles lignes au fichier existant.

    Une date déjà présente est mise à jour, jamais supprimée : le fichier ne fait que grandir, même si une source ne
    renvoie qu'un historique court. Depuis le 29 nov. 2026 :
    - toute valeur passée modifiée est consignée dans data/revisions.csv (rien n'est plus changé en silence) ;
    - l'heure de première collecte de chaque nouvelle ligne est consignée dans data/premiere_vue.csv ;
    - source : provenance écrite dans la colonne `source` des lignes fournies ;
    - combler_seulement : source de secours, qui ajoute les dates manquantes sans jamais écraser une ligne existante.
    """
    nouveau = nouveau.copy()
    nouveau["date"] = nouveau["date"].astype(str)
    if source is not None:
        nouveau["source"] = source
    nouveau = nouveau.drop_duplicates(subset="date", keep="last").set_index("date")
    ancien = lire(nom)
    journal = nom not in SANS_JOURNAL
    if ancien is not None:
        ancien = ancien.drop_duplicates(subset="date", keep="last").set_index("date")
        if combler_seulement:
            nouveau = nouveau.loc[~nouveau.index.isin(ancien.index)]
        if journal:
            _ajouter(REVISIONS, _revisions(nom, ancien, nouveau),
                     ["collecte_utc", "fichier", "date", "colonne", "ancien", "nouveau"])
        neufs = nouveau.index[~nouveau.index.isin(ancien.index)]
        colonnes = list(nouveau.columns) + [c for c in ancien.columns if c not in nouveau.columns]
        tout = nouveau.combine_first(ancien)[colonnes]
    else:
        neufs, tout = nouveau.index, nouveau
    if journal and len(neufs):
        quand = _horodatage()
        _ajouter(PREMIERE_VUE, [{"fichier": nom, "date": d, "premiere_vue_utc": quand} for d in sorted(neufs)],
                 ["fichier", "date", "premiere_vue_utc"])
    tout = tout.sort_index().reset_index()
    os.makedirs(os.path.dirname(chemin(nom)), exist_ok=True)
    tout.to_csv(chemin(nom), index=False, float_format="%.10g")
    return tout


def lire_h4() -> pd.DataFrame | None:
    """Toutes les bougies de 4 heures (un fichier par mois dans data/h4). Colonne date = début UTC."""
    dossier = chemin("h4")
    if not os.path.isdir(dossier):
        return None
    morceaux = [pd.read_csv(os.path.join(dossier, f), dtype={"date": str})
                for f in sorted(os.listdir(dossier)) if f.endswith(".csv")]
    morceaux = [m for m in morceaux if len(m)]
    if not morceaux:
        return None
    df = pd.concat(morceaux, ignore_index=True).drop_duplicates(subset="date", keep="last")
    return df.sort_values("date").reset_index(drop=True)


def ecrire_h4(df: pd.DataFrame, source: str | None = None, combler_seulement: bool = False) -> int:
    """Enregistre les bougies de 4 heures, un fichier par mois (seuls les mois modifiés changent)."""
    df = df.copy()
    df["date"] = df["date"].astype(str)
    n = 0
    for mois, bloc in df.groupby(df["date"].str[:7]):
        n += len(fusionner(f"h4/btc_h4_{mois}.csv", bloc, source=source, combler_seulement=combler_seulement))
    return n


def nb(x: float, d: int = 0) -> str:
    """68500.4 -> '68 500' ; 1.1081 avec d=4 -> '1,1081'."""
    return f"{x:,.{d}f}".replace(",", ESP).replace(".", ",")


def eur(x: float, d: int = 0) -> str:
    return nb(x, d) + ESP + "€"


def usd(x: float, d: int = 0) -> str:
    return nb(x, d) + ESP + "$"


def prix(x_usd: float, fx: float) -> str:
    """Prix du Bitcoin : euros d'abord, dollars entre parenthèses."""
    return f"{eur(x_usd / fx)} ({usd(x_usd)})"


def pct(x: float, d: int = 1) -> str:
    """0.0312 -> '+3,1 %'."""
    return f"{x * 100:+.{d}f}".replace(".", ",") + ESP + "%"


def pct_brut(x: float, d: int = 2) -> str:
    """Valeur déjà exprimée en pourcentage : 0.0102 -> '0,01 %' (signe seulement si négatif)."""
    return f"{x:.{d}f}".replace(".", ",") + ESP + "%"
