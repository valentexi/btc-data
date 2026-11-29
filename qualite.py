# -*- coding: utf-8 -*-
"""
Contrôles de qualité des données enregistrées (28 nov. 2026).

Pour chaque fichier : lignes, période couverte, dates en double, dates dans le désordre, trous dans la série,
bougies incohérentes (haut sous l'ouverture ou la clôture, bas au-dessus, prix nul ou négatif), sauts anormaux
d'une ligne à l'autre et valeurs hors des bornes plausibles. Rien n'est corrigé ni remplacé : les anomalies sont
seulement signalées (`data/etat.json`, section « Qualité des données » de `data/dernier.md`).

Écart entre marchés : le backtest rejoue les bougies Coinbase au comptant, le mode papier (depuis le 15 nov. 2026)
le contrat perpétuel Kraken PF_XBTUSD. `ecart_marches` mesure l'écart entre les deux sur leurs heures communes.

Usage : python qualite.py (affiche le résultat, n'écrit rien).
"""
from __future__ import annotations

import json
import sys

import numpy as np
import pandas as pd

from outils import lire, lire_h4

# nom, fichier (None : bougies de 4 h), pas attendu, bougies OHLC ?, saut maximal de la clôture, bornes par colonne.
# Pas « ouvré » : série des jours de marché, seuls les trous de plus de 5 jours sont comptés.
# Seuils fixés à l'avance, larges : ils servent à repérer une donnée cassée, pas un marché agité.
CONTROLES = [
    ("prix", "btc_jour.csv", "1D", True, 0.40, {}),
    ("h4", None, "4h", True, 0.25, {}),
    ("h1_kraken", "h1_kraken.csv", "1h", True, 0.15, {}),
    ("h1_coinbase", "h1_recent.csv", "1h", True, 0.15, {}),
    ("financement_kraken", "financement_kraken.csv", "1D", False, None, {"taux_8h_pct": (-0.5, 0.5)}),
    ("financement_kraken_h", "financement_kraken_h.csv", "1h", False, None, {"taux_8h_pct": (-0.5, 0.5)}),
    ("financement_deribit", "financement_deribit.csv", "1D", False, None, {"taux_8h_pct": (-1.0, 1.0)}),
    ("dvol", "dvol.csv", "1D", True, None, {"cloture": (5, 400)}),
    ("peur_avidite", "peur_avidite.csv", "1D", False, None, {"valeur": (0, 100)}),
    ("eurusd", "eurusd.csv", "ouvré", False, None, {"eurusd": (0.5, 2.0)}),
    ("macro", "macro.csv", "ouvré", False, None, {"vix": (5, 100), "dxy": (60, 150), "taux_10ans": (-2, 20)}),
    ("onchain", "onchain.csv", "1D", False, None, {"mvrv": (0.1, 10)}),
]
TROU_OUVRE_J = 5          # série des jours ouvrés : un trou de plus de 5 jours est signalé
RECENT_J = 3              # un trou dans les 3 derniers jours (collecte cassée) est une anomalie ; plus ancien : à vérifier


def controler(nom: str, df: pd.DataFrame | None, pas: str, ohlc: bool, saut_max: float | None,
              bornes: dict[str, tuple[float, float]]) -> dict:
    """Contrôle d'un tableau daté. Renvoie le détail et un verdict : ok, à vérifier ou anomalie."""
    r = {"source": nom, "lignes": 0, "debut": "", "fin": "", "doublons": 0, "desordre": 0, "trous": 0,
         "trous_recents": 0, "incoherences": 0, "sauts": [], "hors_bornes": {}, "verdict": "absente"}
    if df is None or not len(df) or "date" not in df.columns:
        return r
    t = pd.to_datetime(df["date"], errors="coerce")
    r["lignes"] = int(len(df))
    r["dates_illisibles"] = int(t.isna().sum())
    t_ok = t.dropna()
    r["debut"], r["fin"] = str(df["date"].iloc[0]), str(df["date"].iloc[-1])
    r["doublons"] = int(t_ok.duplicated().sum())
    r["desordre"] = int((t_ok.diff() <= pd.Timedelta(0)).sum()) - r["doublons"]
    u = pd.DatetimeIndex(t_ok.drop_duplicates().sort_values())
    if len(u) > 1:
        fin_recente = u[-1] - pd.Timedelta(days=RECENT_J)
        if pas == "ouvré":
            ecarts = pd.Series(u[1:] - u[:-1], index=u[1:])
            trous = ecarts[ecarts > pd.Timedelta(days=TROU_OUVRE_J)]
            r["trous"] = int(len(trous))
            r["trous_recents"] = int((trous.index > fin_recente).sum())
        else:
            attendu = pd.date_range(u[0], u[-1], freq=pas)
            manquants = attendu.difference(u)
            r["trous"] = int(len(manquants))
            r["trous_recents"] = int((manquants > fin_recente).sum())
            r["exemples_trous"] = [str(x)[:16] for x in manquants[-3:]]
    if ohlc and {"ouverture", "haut", "bas", "cloture"} <= set(df.columns):
        o, h, l, c = (pd.to_numeric(df[k], errors="coerce") for k in ("ouverture", "haut", "bas", "cloture"))
        mauvais = (h < np.fmax(o, c)) | (l > np.fmin(o, c)) | (l <= 0) | o.isna() | c.isna()
        r["incoherences"] = int(mauvais.sum())
        r["exemples_incoherences"] = [str(x) for x in df["date"][mauvais].tail(3)]
    if saut_max is not None and "cloture" in df.columns:
        c = pd.to_numeric(df["cloture"], errors="coerce")
        var = (c / c.shift(1) - 1).abs()
        r["sauts"] = [f"{d} ({v:+.0%})" for d, v in zip(df["date"][var > saut_max], var[var > saut_max])][-5:]
    for col, (lo, hi) in bornes.items():
        if col in df.columns:
            v = pd.to_numeric(df[col], errors="coerce")
            n = int(((v < lo) | (v > hi)).sum())
            if n:
                r["hors_bornes"][col] = n
    graves = r["doublons"] or r["desordre"] > 0 or r["incoherences"] or r["hors_bornes"] or r["trous_recents"] \
        or r["dates_illisibles"]
    r["verdict"] = "anomalie" if graves else ("à vérifier" if r["trous"] or r["sauts"] else "ok")
    return r


def ecart_marches(spot: pd.DataFrame | None, perp: pd.DataFrame | None) -> dict | None:
    """Écart du contrat perpétuel Kraken au comptant Coinbase, clôtures horaires communes (en fraction)."""
    if spot is None or perp is None:
        return None
    m = spot[["date", "cloture"]].merge(perp[["date", "cloture"]], on="date", suffixes=("_spot", "_perp"))
    m = m.dropna()
    if len(m) < 24:
        return None
    e = m["cloture_perp"] / m["cloture_spot"] - 1
    a = e.abs()
    return {"heures": int(len(m)), "debut": str(m["date"].iloc[0]), "fin": str(m["date"].iloc[-1]),
            "moyen": float(e.mean()), "median_abs": float(a.median()), "p95_abs": float(a.quantile(0.95)),
            "max_abs": float(a.max())}


# Disponibilité au moment du signal (29 nov. 2026). Une décision à la clôture du jour J se prend à 0 h UTC le
# lendemain ; une donnée journalière datée J avec un retard supposé de r jours (backtest.RETARD_JOURS) doit être
# publiée avant 0 h UTC le jour J + 1 + r. L'heure de première collecte (data/premiere_vue.csv) est une borne haute
# de la publication : vue avant l'heure de décision = disponibilité confirmée ; vue après = non confirmée (le robot
# passe toutes les 3 à 9 heures), pas forcément une fuite.
DISPONIBILITE = {"onchain.csv": 1, "macro.csv": 1, "peur_avidite.csv": 0, "financement_kraken.csv": 0,
                 "financement_deribit.csv": 0, "btc_jour.csv": 0}


def disponibilite(vue: pd.DataFrame | None) -> list[dict]:
    out = []
    if vue is None or not len(vue):
        return out
    for fichier, retard in DISPONIBILITE.items():
        v = vue[vue["fichier"] == fichier]
        if not len(v):
            continue
        fin_jour = pd.to_datetime(v["date"].str[:10], utc=True) + pd.Timedelta(days=1)
        decision = fin_jour + pd.Timedelta(days=retard)
        t = pd.to_datetime(v["premiere_vue_utc"], utc=True)
        delai = (t - fin_jour).dt.total_seconds() / 3600
        out.append({"fichier": fichier, "retard_suppose_j": retard, "lignes": int(len(v)),
                    "confirmees": int((t <= decision).sum()), "delai_median_h": float(delai.median()),
                    "delai_max_h": float(delai.max())})
    return out


def tout_controler() -> dict:
    sources = []
    for nom, fichier, pas, ohlc, saut, bornes in CONTROLES:
        try:
            df = lire_h4() if fichier is None else lire(fichier)
            sources.append(controler(nom, df, pas, ohlc, saut, bornes))
        except Exception as e:  # noqa: BLE001 - un fichier illisible est une anomalie, pas un arrêt
            sources.append({"source": nom, "verdict": "anomalie", "erreur": str(e)})
    try:
        ecart = ecart_marches(lire("h1_recent.csv"), lire("h1_kraken.csv"))
    except Exception:  # noqa: BLE001
        ecart = None
    try:
        dispo = disponibilite(lire("premiere_vue.csv"))
    except Exception:  # noqa: BLE001
        dispo = []
    try:
        rev = lire("revisions.csv")
        revisions = {} if rev is None else rev.groupby("fichier").size().astype(int).to_dict()
    except Exception:  # noqa: BLE001
        revisions = {}
    return {"sources": sources, "ecart_spot_perp": ecart, "disponibilite": dispo, "revisions": revisions,
            "anomalies": sum(s["verdict"] == "anomalie" for s in sources),
            "a_verifier": sum(s["verdict"] == "à vérifier" for s in sources)}


def section(q: dict) -> list[str]:
    """Section « Qualité des données » du relevé."""
    def pc(x):
        return f"{x * 100:.2f}".replace(".", ",") + " %"

    L = ["## Qualité des données"]
    if q["anomalies"]:
        L.append(f"**Attention : {q['anomalies']} fichier(s) en anomalie** (doublons, désordre, bougie incohérente, "
                 "valeur hors bornes ou trou récent). Rien n'est corrigé automatiquement.")
    else:
        L.append("Aucune anomalie bloquante." + (f" {q['a_verifier']} fichier(s) à vérifier (trous anciens ou sauts "
                                                "inhabituels)." if q["a_verifier"] else ""))
    L.append("")
    L.append("| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for s in q["sources"]:
        if "erreur" in s:
            L.append(f"| {s['source']} | | | | | | | | anomalie : {s['erreur']} |")
            continue
        hb = ", ".join(f"{k} {v}" for k, v in s.get("hors_bornes", {}).items())
        L.append(f"| {s['source']} | {s['lignes']} | {s['debut'][:10]} → {s['fin'][:16]} | {s['doublons']} | "
                 f"{s['trous']} ({s['trous_recents']}) | {s['incoherences']} | {'; '.join(s['sauts'][-2:])} | {hb} | "
                 f"{s['verdict']} |")
    L.append("")
    if q.get("disponibilite"):
        L.append("Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard "
                 "supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » "
                 "si la ligne a été vue avant l'heure de décision.")
        L.append("")
        L.append("| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |")
        L.append("|---|---|---|---|---|---|")
        for x in q["disponibilite"]:
            h = [f"{x[k]:.1f}".replace(".", ",") for k in ("delai_median_h", "delai_max_h")]
            L.append(f"| {x['fichier']} | {x['retard_suppose_j']} j | {x['lignes']} | {x['confirmees']} | "
                     f"{h[0]} h | {h[1]} h |")
        L.append("")
        if any(x["retard_suppose_j"] == 0 and x["confirmees"] < x["lignes"] for x in q["disponibilite"]):
            L.append("Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix "
                     "de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne "
                     "passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la "
                     "mesure, pas une fuite démontrée.")
            L.append("")
    if q.get("revisions"):
        L.append("Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : "
                 + ", ".join(f"{k} {v}" for k, v in sorted(q["revisions"].items())) + ".")
        L.append("")
    e = q.get("ecart_spot_perp")
    if e:
        L.append(f"Écart du contrat perpétuel Kraken au comptant Coinbase ({e['heures']} clôtures horaires communes, "
                 f"{e['debut'][:10]} → {e['fin'][:10]}) : en moyenne {pc(e['moyen'])}, écart absolu médian "
                 f"{pc(e['median_abs'])}, 95 % des heures sous {pc(e['p95_abs'])}, au plus {pc(e['max_abs'])}. "
                 "Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) "
                 "ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.")
        L.append("")
    return L


if __name__ == "__main__":
    q = tout_controler()
    print(json.dumps(q, ensure_ascii=False, indent=1, default=str))
    sys.exit(0)
