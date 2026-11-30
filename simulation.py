# -*- coding: utf-8 -*-
"""
Simulation d'un trade sur des bougies de 4 heures.

Conventions (toutes défavorables au trader quand il y a un doute) :
- si le stop et un objectif sont touchés dans la même bougie, on compte le stop ;
- une ouverture au-delà du stop sort au prix d'ouverture (perte supérieure à 1 R) ;
- après le premier objectif, le stop passe au prix d'entrée à partir de la bougie suivante ;
- le financement n'est jamais inventé : s'il manque sur la période, le résultat
  « avec financement » vaut NaN et seul le résultat « hors financement » est donné.

Résultat en R : 1 R = perte quand le stop saute, frais et glissement compris.
"""
from __future__ import annotations

import os

import numpy as np
import pandas as pd


def _param(nom: str, defaut: float) -> float:
    """Hypothèse d'exécution, modifiable par variable d'environnement (BTC_<NOM>) ; enregistrée dans le manifeste."""
    v = os.environ.get(f"BTC_{nom}")
    return float(v) if v not in (None, "") else defaut


# Hypothèses d'exécution (toutes listées dans rapport/backtest.md et rapport/manifeste.json) :
FRAIS = _param("FRAIS", 0.0005)              # 0,05 % par ordre (barème Kraken, premier palier), à l'entrée et à la sortie
GLISSEMENT = _param("GLISSEMENT", 0.0010)    # 0,10 % sur toute sortie par stop (ordre stop exécuté au marché)
# Glissement des ordres au marché sans stop : entrée à l'ouverture, sortie à la clôture en fin de durée. 0 par défaut
# (hypothèse optimiste, déclarée comme telle) : l'écart perpétuel/comptant mesuré est de 0,01 % en médiane, mais le
# spread réel n'est pas collecté.
GLISSEMENT_MARCHE = _param("GLISSEMENT_MARCHE", 0.0)
HEURES_JOUR = 24       # un total journalier de financement ne compte que s'il réunit les 24 taux horaires du jour
FRAIS_STRESS = _param("FRAIS_STRESS", 0.0010)              # conditions dégradées : frais doublés
GLISSEMENT_STRESS = _param("GLISSEMENT_STRESS", 0.0030)    # et glissement triplé
HYPOTHESES = {
    "frais_par_ordre": FRAIS, "glissement_sortie_stop": GLISSEMENT, "glissement_ordres_marche": GLISSEMENT_MARCHE,
    "frais_stress": FRAIS_STRESS, "glissement_stress": GLISSEMENT_STRESS,
    "stop_et_objectif_meme_bougie": "stop compté", "ouverture_au_dela_du_stop": "sortie à l'ouverture",
    "ordre_limite": "exécuté dès que le prix touche le niveau (optimiste) ; rempli en cours de bougie : objectifs de "
                    "cette bougie ignorés, stop compté (le prix a forcément franchi le niveau avant un stop situé "
                    "au-delà) ; rempli à l'ouverture (ouverture déjà meilleure que le niveau) : bougie entière, comme "
                    "une entrée au marché",
    "financement": "réel ; total du jour (24 taux horaires, sinon inconnu) réparti également sur ses bougies, ou taux "
                   "horaires quand ils sont fournis (papier) ; bougie tenue en entier : payé ou reçu ; bougie tenue en "
                   "partie (sortie, entrée en cours de bougie) : payé s'il coûte, jamais reçu ; jamais supposé quand il "
                   "manque",
    "entree": "ouverture de la bougie qui suit le signal",
}


def barres(h4: pd.DataFrame, fin_jour: dict[str, float] | None = None, pas_h: int = 4,
           fin_horaire: pd.Series | None = None) -> dict:
    """Prépare les tableaux pour des bougies de `pas_h` heures (4 par défaut, 1 pour le suivi papier).

    fin_jour : part payée par les longs chaque jour (fraction), par date ; répartie également entre les bougies du jour.
    fin_horaire (facultatif, depuis le 30 nov. 2026) : part payée par les longs pour chaque heure (fraction), indexée par
    le début de l'heure (UTC). Une bougie dont toutes les heures sont connues reçoit la somme de ses taux horaires ;
    sinon, la part du total journalier."""
    t = pd.to_datetime(h4["date"], utc=True)
    B = {
        "t": t.dt.tz_convert(None).to_numpy().astype("datetime64[s]"),   # début de chaque bougie, UTC
        "date": h4["date"].to_numpy(),
        "jour": h4["date"].str[:10].to_numpy(),
        "o": h4["ouverture"].to_numpy(float),
        "h": h4["haut"].to_numpy(float),
        "l": h4["bas"].to_numpy(float),
        "c": h4["cloture"].to_numpy(float),
        "n": len(h4),
        "pas_h": pas_h,
    }
    fin = np.full(len(h4), np.nan)
    if fin_jour:
        fin = np.array([fin_jour.get(j, np.nan) for j in B["jour"]], float) / (24.0 / pas_h)
    if fin_horaire is not None and len(fin_horaire):
        cle = pd.DatetimeIndex(fin_horaire.index).tz_localize(None).to_numpy().astype("datetime64[s]").astype("int64")
        sh = pd.Series(np.asarray(fin_horaire, float), index=cle)
        sh = sh[~sh.index.duplicated(keep="last")]
        tot = np.zeros(len(h4))
        for k in range(pas_h):
            heure = (B["t"] + np.timedelta64(k, "h")).astype("int64")
            tot += sh.reindex(heure).to_numpy(float)           # une heure manquante : NaN
        fin = np.where(np.isnan(tot), fin, tot)
    B["fin"] = fin
    return B


def financement_journalier(df: pd.DataFrame | None, col: str = "cumul_jour_pct") -> dict[str, float]:
    """Part payée par les longs chaque jour (fraction), lue dans un fichier de financement journalier (en %).

    Jour incomplet (moins de HEURES_JOUR taux horaires, colonne `releves`) : absent, donc inconnu, jamais complété
    (audit du 30 nov. 2026 : avant, la somme des heures présentes sous-estimait le financement de ces jours)."""
    if df is None or not len(df):
        return {}
    n = df["releves"] if "releves" in df.columns else pd.Series(HEURES_JOUR, index=df.index)
    return {d: v / 100.0 for d, v, k in zip(df["date"], df[col], n) if v == v and not k < HEURES_JOUR}


def simuler(B: dict, i: int, sens: int, stop: float, obj1: float | None, obj2: float, i_max: int,
            entree: float | None = None) -> dict | None:
    """Un trade. Entrée à l'ouverture de la bougie i, ou au prix `entree` (ordre limite exécuté dans la bougie i).

    obj1 = None : sortie unique à obj2. Sinon : moitié à obj1, stop ramené à l'entrée, reste à obj2.
    Renvoie None si le stop est déjà dépassé au moment d'entrer.

    Ordre limite (`entree` différent de l'ouverture de la bougie i) : rempli en cours de bougie, en venant de l'ouverture.
    Le stop, situé au-delà du niveau, ne peut être atteint qu'après le remplissage : il est compté dans la bougie i.
    Les objectifs, du côté de l'ouverture, ont pu être touchés avant : ils sont ignorés dans la bougie i (prudent).
    `entree` égal à l'ouverture : l'ordre est rempli à l'ouverture, la bougie entière suit l'entrée (audit du 30 nov.
    2026 ; avant, ses objectifs étaient ignorés à tort).
    """
    o, h, l, c, fin = B["o"], B["h"], B["l"], B["c"], B["fin"]
    E = float(o[i]) if entree is None else float(entree)
    en_cours = entree is not None and E != float(o[i])       # ordre limite rempli en cours de bougie
    d = sens * (E - stop) / E
    if not d > 0:
        return None
    i_max = min(i_max, B["n"] - 1)
    if i > i_max:
        return None
    reste, brut, part_stop = 1.0, 0.0, 0.0
    fin_cum, fin_ok = 0.0, True
    stop_c, moitie_faite = stop, obj1 is None
    motif, j = "durée", i
    for j in range(i, i_max + 1):
        r0, fini = reste, False
        if j > i and sens * (o[j] - stop_c) <= 0:           # ouverture au-delà du stop
            brut += reste * sens * (o[j] / E - 1)
            part_stop += reste
            motif = "stop" if stop_c == stop else "stop à l'entrée"
            reste, fini = 0.0, True
        elif (l[j] <= stop_c if sens == 1 else h[j] >= stop_c):   # stop prioritaire dans la bougie
            brut += reste * sens * (stop_c / E - 1)
            part_stop += reste
            motif = "stop" if stop_c == stop else "stop à l'entrée"
            reste, fini = 0.0, True
        elif not (j == i and en_cours):   # ordre limite exécuté en cours de bougie : ses extrêmes ont pu précéder l'entrée
            remonter = False
            if not moitie_faite and (h[j] >= obj1 if sens == 1 else l[j] <= obj1):
                brut += 0.5 * sens * (obj1 / E - 1)
                reste, moitie_faite, remonter = 0.5, True, True
            if moitie_faite and (h[j] >= obj2 if sens == 1 else l[j] <= obj2):
                brut += reste * sens * (obj2 / E - 1)
                reste, motif, fini = 0.0, "objectif", True
            if remonter:
                stop_c = E
        # Financement de la bougie (audit du 30 nov. 2026) : la part tenue toute la bougie le paie ou le reçoit ; la part
        # présente une partie seulement (sortie pendant la bougie, entrée en cours de bougie) le paie s'il coûte et ne le
        # reçoit pas (l'heure exacte de sortie ou d'entrée est inconnue : convention prudente).
        entiere = 0.0 if (j == i and en_cours) else reste
        partielle = r0 - entiere
        if np.isnan(fin[j]):
            fin_ok = False
        else:
            cout = sens * fin[j]                              # > 0 : la position paie
            fin_cum += cout * entiere + (cout * partielle if cout > 0 else 0.0)
        if fini:
            break
    ouvert = reste > 0
    if ouvert:                                                # sortie à la clôture de la dernière bougie
        brut += reste * sens * (c[j] / E - 1)
        motif = "durée" if (obj1 is None or reste == 1.0) else "objectif 1 puis durée"
    marche = (1.0 if entree is None else 0.0) + (reste if ouvert else 0.0)    # parts traitées au marché sans stop
    risque = d + 2 * FRAIS + GLISSEMENT + GLISSEMENT_MARCHE
    net = brut - 2 * FRAIS - GLISSEMENT * part_stop - GLISSEMENT_MARCHE * marche
    net_stress = brut - 2 * FRAIS_STRESS - GLISSEMENT_STRESS * part_stop - GLISSEMENT_MARCHE * marche
    return {
        "i": i, "j": j, "sens": sens, "entree": E, "stop": stop, "d": d,
        "t_entree": B["date"][i], "t_sortie": B["date"][j],
        "brut": brut, "net": net, "R": net / risque, "R_stress": net_stress / risque,
        "R_fin": (net - fin_cum) / risque if fin_ok else np.nan,
        "fin": fin_cum if fin_ok else np.nan,
        "motif": motif, "obj1_touche": bool(moitie_faite and obj1 is not None),
    }


def plan_structure(E: float, sens: int, stop: float, d_min: float = 0.015, d_max: float = 0.06):
    """Borne la distance du stop : trop proche -> ramené à d_min ; trop loin -> pas de trade (None)."""
    d = sens * (E - stop) / E
    if d > d_max:
        return None
    if d < d_min:
        d = d_min
        stop = E * (1 - sens * d)
    return stop, d
