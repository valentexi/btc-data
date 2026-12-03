#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests locaux, sans réseau.

1. Simulation d'un trade sur bougies de 4 heures : cas construits à la main.
2. Statistiques : épisodes, bootstrap par blocs.
3. Mode papier : chaque type de déclencheur.
4. Collecte : réponses simulées au format exact de chaque API, relance, pannes.
5. Backtest de bout en bout sur un historique artificiel, sans regard vers l'avenir.

Usage : python tests/test_local.py [--rapport]
"""
from __future__ import annotations

import datetime as dt
import io
import json
import os
import re
import sys
import tempfile
import zipfile

import numpy as np
import pandas as pd

ICI = os.path.dirname(os.path.abspath(__file__))
TMP = tempfile.mkdtemp(prefix="btc-test-")
os.environ["BTC_DATA_DIR"] = os.path.join(TMP, "data")
os.environ["BTC_RAPPORT_DIR"] = os.path.join(TMP, "rapport")
os.environ["BTC_PLANS"] = os.path.join(TMP, "papier", "plans.csv")
sys.path.insert(0, os.path.dirname(ICI))

import backtest  # noqa: E402
import collecte  # noqa: E402
import outils  # noqa: E402
import papier  # noqa: E402
import simulation as sim  # noqa: E402
import stats  # noqa: E402

ECHECS = []


def verifier(nom: str, condition: bool, detail: str = "") -> None:
    print(f"{'ok   ' if condition else 'ECHEC'} {nom} {detail}")
    if not condition:
        ECHECS.append(nom)


def proche(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol


# ------------------------------------------------------------ 1. simulation
def bougies(lignes, debut="2024-01-01 00:00", fin=0.0):
    """lignes : (ouverture, haut, bas, clôture), bougies de 4 heures consécutives."""
    df = pd.DataFrame(lignes, columns=["ouverture", "haut", "bas", "cloture"]).astype(float)
    t0 = pd.Timestamp(debut)
    df["date"] = [(t0 + pd.Timedelta(hours=4 * i)).strftime("%Y-%m-%d %H:%M") for i in range(len(df))]
    jours = {d[:10] for d in df["date"]}
    return sim.barres(df, None if fin is None else {j: fin for j in jours})


def test_simulation():
    F, G = sim.FRAIS, sim.GLISSEMENT
    risque = 0.04 + 2 * F + G
    plat = (100, 100, 100, 100)

    B = bougies([(100, 102, 99, 101), (101, 107, 100, 106), plat])            # long, objectif unique
    t = sim.simuler(B, 0, 1, 96, None, 106.5, 2)
    verifier("long objectif unique", t["motif"] == "objectif" and proche(t["net"], 0.065 - 2 * F)
             and proche(t["R"], (0.065 - 2 * F) / risque), f"{t['R']:.3f}")

    B = bougies([(100, 101, 95, 96), plat])                                    # long, stop
    t = sim.simuler(B, 0, 1, 96, None, 106.5, 1)
    verifier("long stop = −1 R exactement", t["motif"] == "stop" and proche(t["R"], -1.0), f"{t['R']:.4f}")

    B = bougies([(100, 108, 95, 104), plat])                                   # les deux dans la même bougie
    t = sim.simuler(B, 0, 1, 96, None, 106.5, 1)
    verifier("même bougie : stop prioritaire", t["motif"] == "stop")

    B = bougies([(100, 101, 99, 100), (90, 91, 89, 90), plat])                 # ouverture en écart sous le stop
    t = sim.simuler(B, 0, 1, 96, None, 106.5, 2)
    verifier("écart : sortie à l'ouverture, pire que 1 R", t["motif"] == "stop" and t["R"] < -2.0, f"{t['R']:.2f}")

    B = bougies([(100, 101, 99, 100), (100, 102, 99, 101), (101, 103, 100, 102), (102, 110, 102, 110)])
    t = sim.simuler(B, 0, 1, 96, None, 106.5, 2)                                # sortie à la durée
    verifier("durée : clôture de la dernière bougie", t["motif"] == "durée" and proche(t["net"], 0.02 - 2 * F))

    B = bougies([(100, 101, 98, 99), (99, 100, 93, 94), plat])                 # short, objectif
    t = sim.simuler(B, 0, -1, 104, None, 93.5, 2)
    verifier("short objectif", t["motif"] == "objectif" and proche(t["net"], 0.065 - 2 * F))
    B = bougies([(100, 105, 99, 104), plat])
    t = sim.simuler(B, 0, -1, 104, None, 93.5, 1)
    verifier("short stop = −1 R", t["motif"] == "stop" and proche(t["R"], -1.0))

    # Gestion en deux temps : moitié à l'objectif 1, stop ramené à l'entrée, reste à l'objectif 2
    B = bougies([(100, 105, 99, 104), (104, 110, 103, 109), plat])
    t = sim.simuler(B, 0, 1, 96, 104.8, 109.6, 2)
    verifier("deux objectifs atteints", t["motif"] == "objectif"
             and proche(t["net"], 0.5 * 0.048 + 0.5 * 0.096 - 2 * F), f"{t['net']:.5f}")
    B = bougies([(100, 105, 99, 104), (104, 104, 99.5, 100), plat])
    t = sim.simuler(B, 0, 1, 96, 104.8, 109.6, 2)
    verifier("objectif 1 puis stop à l'entrée", t["motif"] == "stop à l'entrée"
             and proche(t["net"], 0.5 * 0.048 - 2 * F - 0.5 * G), f"{t['net']:.5f}")
    B = bougies([(100, 105, 99.5, 104), plat, plat])
    t = sim.simuler(B, 0, 1, 96, 104.8, 109.6, 0)
    verifier("stop à l'entrée inactif dans la bougie de l'objectif 1", t["motif"] == "objectif 1 puis durée"
             and proche(t["net"], 0.5 * 0.048 + 0.5 * 0.04 - 2 * F), f"{t['net']:.5f}")

    # Financement : jamais inventé
    B = bougies([(100, 101, 99, 100)] * 6, fin=0.0012)                           # 0,12 % par jour, 6 bougies
    tl, ts = sim.simuler(B, 0, 1, 90, None, 120, 5), sim.simuler(B, 0, -1, 110, None, 80, 5)
    rl = 0.10 + 2 * F + G
    verifier("financement : le long paie, le short encaisse",
             proche(tl["R_fin"], (-2 * F - 0.0012) / rl) and proche(ts["R_fin"], (-2 * F + 0.0012) / rl),
             f"{tl['R_fin']:.4f} {ts['R_fin']:.4f}")
    verifier("financement absent du résultat de base", proche(tl["R"], -2 * F / rl))
    B = bougies([(100, 101, 99, 100)] * 6, fin=None)
    t = sim.simuler(B, 0, 1, 90, None, 120, 5)
    verifier("financement inconnu : NaN, pas d'hypothèse", t["R_fin"] != t["R_fin"] and proche(t["R"], -2 * F / rl))

    verifier("stop déjà dépassé : pas de trade", sim.simuler(B, 0, 1, 101, None, 120, 5) is None)
    t = sim.simuler(bougies([(100, 101, 97, 98), plat]), 0, 1, 94, None, 110, 1, entree=98.0)
    verifier("ordre limite : entrée au prix demandé", proche(t["entree"], 98.0))
    verifier("stop de structure borné", sim.plan_structure(100, 1, 99.5)[1] == 0.015
             and sim.plan_structure(100, 1, 90) is None and proche(sim.plan_structure(100, -1, 103)[1], 0.03))
    verifier("coûts dégradés plus lourds", tl["R_stress"] < tl["R"])


# ------------------------------------------------------------ 2. statistiques
def test_stats():
    t = ["2024-01-01 00:00", "2024-01-03 00:00", "2024-01-05 00:00", "2024-02-01 00:00", "2024-02-02 00:00",
         "2024-03-20 00:00"]
    ep = stats.episodes(t)
    verifier("épisodes : écart de plus de 10 jours", list(ep) == [0, 0, 0, 1, 1, 2], str(list(ep)))
    continu = [f"2024-01-{j:02d} 00:00" for j in range(1, 29)] + [f"2024-02-{j:02d} 00:00" for j in range(1, 29)]
    verifier("épisodes : 30 jours au plus", stats.episodes(continu).max() == 1, str(stats.episodes(continu).max()))
    rng = np.random.default_rng(1)
    # 40 épisodes de 10 trades identiques : l'intervalle par épisodes doit être bien plus large que l'intervalle naïf
    moy = rng.normal(0.0, 1.0, 40)
    r = np.repeat(moy, 10)
    ep = np.repeat(np.arange(40), 10)
    lo, hi = stats.ic_episodes(r, ep)
    naif = 1.96 * r.std(ddof=1) / np.sqrt(len(r))
    verifier("bootstrap par épisodes plus large que l'intervalle naïf", (hi - lo) / 2 > 2.5 * naif,
             f"{(hi - lo) / 2:.3f} contre {naif:.3f}")
    verifier("intervalle autour de la moyenne", lo < r.mean() < hi)
    idx = next(stats.tirages_blocs(100, 30, 1))
    verifier("blocs consécutifs", len(idx) == 100 and (np.diff(idx)[:29] == 1).all())
    tr = [{"R": 1.0, "R_fin": float("nan"), "R_stress": 0.9, "t_entree": f"2024-{m:02d}-01 00:00"} for m in range(1, 13)]
    s = stats.resume(tr * 3, "2024-07-01")
    verifier("verdict : jamais « validé »", "candidat" in stats.verdict({**s, "lo": 0.5, "hi": 1.5, "episodes": 12}, 0.0)
             and stats.verdict({**s, "n": 10}, 0.0) == "échantillon insuffisant"
             and stats.verdict({**s, "lo": -0.1, "hi": 0.4, "episodes": 12}, 0.0) == "pas d'avantage démontré")


# ------------------------------------------------------------ 3. mode papier
def test_papier():
    base = {"id": "T", "source": "test", "risque_eur": "2.5", "zone_bas": "", "zone_haut": "", "niveau": "",
            "entree": "", "obj1": "", "expire_utc": "2024-01-03T00:00", "sortie_utc": "2024-01-04T00:00"}
    #            0 h              4 h              8 h               12 h             16 h            20 h
    B = bougies([(100, 101, 99, 100), (100, 103, 100, 102), (102, 102.5, 98, 98.5), (98.5, 99, 93, 94),
                 (94, 95, 93.5, 94), (94, 94, 94, 94), (94, 94, 94, 94)])
    # Short sur rebond raté : zone 101,5–103 touchée à 4 h, clôture sous 99 à 8 h, entrée à l'ouverture de 12 h
    pl = {**base, "cree_utc": "2024-01-01T03:00", "sens": "short", "declencheur": "zone_cloture_4h",
          "zone_bas": "101.5", "zone_haut": "103", "niveau": "99", "stop": "103.5", "obj2": "93.5"}
    r = papier.evaluer(pl, B)
    verifier("papier : rebond raté déclenché", r["etat"] == "clos" and r["t_entree"] == "2024-01-01 12:00"
             and proche(r["prix_entree"], 98.5) and r["motif"] == "objectif", str(r["etat"]) + " " + str(r["t_entree"]))
    verifier("papier : résultat en euros", proche(r["eur"], r["R"] * 2.5) and r["R"] > 0)
    # Même plan créé après le passage dans la zone : pas de déclenchement
    r = papier.evaluer({**pl, "cree_utc": "2024-01-01T08:30"}, B)
    verifier("papier : zone touchée avant la création, ignorée", r["etat"] == "en attente du déclencheur", r["etat"])
    # Expiration avant la clôture qui déclenche
    r = papier.evaluer({**pl, "expire_utc": "2024-01-01T10:00"}, B)
    verifier("papier : expiré sans entrée", r["etat"] == "expiré sans entrée", r["etat"])
    # Clôture journalière : seule la bougie de 20 h compte
    pj = {**base, "cree_utc": "2024-01-01T01:00", "sens": "short", "declencheur": "cloture_jour", "niveau": "95",
          "stop": "97", "obj2": "90"}
    r = papier.evaluer(pj, B)
    verifier("papier : clôture journalière", r["t_entree"] == "2024-01-02 00:00" and r["etat"] == "ouvert", r["etat"])
    r = papier.evaluer({**pj, "declencheur": "cloture_4h"}, B)
    verifier("papier : clôture 4 heures", r["t_entree"] == "2024-01-01 16:00", r["t_entree"])
    # Ordre limite long à 99 : touché dans la bougie de 8 h
    r = papier.evaluer({**base, "cree_utc": "2024-01-01T04:00", "sens": "long", "declencheur": "limite", "entree": "99",
                        "stop": "97", "obj2": "101"}, B)
    verifier("papier : ordre limite", r["t_entree"] == "2024-01-01 08:00" and proche(r["prix_entree"], 99.0)
             and r["motif"] == "stop", f"{r['t_entree']} {r['motif']}")
    r = papier.evaluer({**base, "cree_utc": "2024-01-01T00:00", "sens": "long", "declencheur": "immediat",
                        "stop": "", "obj2": "110"}, B)
    verifier("papier : plan incomplet signalé", r["etat"] == "plan incomplet")
    # Suivi heure par heure : plan créé à 0 h 08, zone touchée à 1 h, clôture 4 h (bougie de 3 h) sous le niveau
    hh = pd.DataFrame([(100, 100.5, 99.5, 100), (100, 102, 100, 101.5), (101.5, 101.6, 99, 99.5), (99.5, 99.8, 98, 98.6),
                       (98.6, 98.7, 96, 96.5), (96.5, 96.6, 93, 93.4), (93.4, 93.5, 93.2, 93.3)],
                      columns=["ouverture", "haut", "bas", "cloture"]).astype(float)
    hh["date"] = [f"2024-01-01 {k:02d}:00" for k in range(len(hh))]
    B1 = sim.barres(hh, {"2024-01-01": 0.0}, pas_h=1)
    ph = {**pl, "cree_utc": "2024-01-01T00:08", "zone_bas": "101.5", "zone_haut": "103", "niveau": "99"}
    r = papier.evaluer(ph, B1)
    verifier("papier : déclencheur à l'heure près", r["t_entree"] == "2024-01-01 04:00" and proche(r["prix_entree"], 98.6)
             and r["motif"] == "objectif", f"{r['etat']} {r['t_entree']}")
    r = papier.evaluer({**ph, "niveau": "99.6"}, B1)   # la clôture de 2 h est sous 99,6 mais ne termine pas une bougie de 4 h
    verifier("papier : seules les clôtures de 4 heures comptent", r["t_entree"] == "2024-01-01 04:00", r["t_entree"])
    r = papier.evaluer({**ph, "cree_utc": "2024-01-01T02:30"}, B1)   # créé après le passage dans la zone
    verifier("papier : heure de création respectée", r["etat"] != "clos", r["etat"])
    verifier("papier : référence long dénouée au stop", proche(papier.reference(pl, B, 1), -1.0))
    tard = {**pl, "cree_utc": "2024-01-02T00:00"}
    verifier("papier : référence non dénouée = NaN", papier.reference(tard, B, 1) != papier.reference(tard, B, 1))


def test_scenarios_et_bougies():
    # Choix des bougies : fixé par la date de création du plan
    def faux(nom):
        return {"t": np.array(["2026-11-01T00:00"], dtype="datetime64[s]"), "nom": nom}
    b1, b4, bk = faux("h1"), faux("h4"), faux("kraken")
    choix = lambda cree, k=bk: papier.choisir_bougies({"cree_utc": cree}, b1, b4, k)  # noqa: E731
    verifier("bougies : contrat Kraken à partir de la date de bascule seulement",
             choix("2026-11-15T18:59")[0]["nom"] == "h1" and choix("2026-11-15T18:59")[1] == "Coinbase"
             and choix("2026-11-15T19:00")[0]["nom"] == "kraken" and choix("2026-11-15T19:00")[1] == "contrat Kraken"
             and choix("2026-11-16T00:00", None)[0]["nom"] == "h1" and choix("2026-10-01T00:00")[0]["nom"] == "h4")
    verifier("configuration : lue dans la note, sinon dans la table",
             papier.configuration("P7", "Rebond raté ; configuration D-S au backtest : pas d avantage", {}) == "D-S"
             and papier.configuration("P8", "Cassure ; soumis à un financement", {}) == ""
             and papier.configuration("P8", "Cassure", {"P8": "C-S"}) == "C-S"
             and papier.configuration("P9", "config B-S-mm200", {}) == "B-S-mm200"
             and papier.configuration("P9", "B-L-mm200s : rebond sur la moyenne 200 semaines", {}) == "B-L-mm200s")
    # Scénario : jugé sur la clôture de la dernière bougie de 4 heures terminée à l'échéance
    B = bougies([(100, 101, 99, 100)] * 5 + [(100, 101, 94, 95), (95, 120, 95, 118), (118, 119, 117, 118)])
    sc = {"id": "S", "cree_utc": "2024-01-01T02:00", "horizon_j": "1", "seuil_bas": "100", "seuil_haut": "110",
          "p_baissier": "50", "p_neutre": "30", "p_haussier": "20"}
    tot = pd.Timestamp("2024-01-01T03:00", tz="UTC")
    r = papier.evaluer_scenario(sc, B, tot)
    verifier("scénario : issue, probabilité donnée et score de Brier", r["etat"] == "résolu" and r["issue"] == "baissier"
             and proche(r["prix"], 95) and proche(r["p_issue"], 0.5) and proche(r["brier"], 0.38) and r["compte"] == "oui",
             str(r))
    r_a = papier.evaluer_scenario({**sc, "source": "claude (signal 1)"}, B, tot)
    r_v = papier.evaluer_scenario({**sc, "id": "S2", "source": "veille du 1er janv."}, B, tot)
    for r_ in (r_a, r_v):
        r_["seuils"] = "100–110"
    txt = "\n".join(papier.section_scenarios([r_a, r_v], 1.1))
    verifier("scénarios : veille quotidienne et analyses jugées à part",
             "| analyses à la demande | 1 |" in txt and "| veille quotidienne | 1 |" in txt, txt[:300])
    txt = "\n".join(papier.section_scenarios([r_a], 1.1))
    verifier("scénarios : pas de tableau par série sans prévision de la veille", "veille quotidienne" not in txt)
    r = papier.evaluer_scenario(sc, B, pd.Timestamp("2024-01-01T09:00", tz="UTC"))
    verifier("scénario : enregistré trop tard, non compté", r["etat"] == "résolu" and r["compte"].startswith("non"))
    r = papier.evaluer_scenario({**sc, "horizon_j": "2"}, B, tot)
    verifier("scénario : en cours tant que l'échéance n'est pas couverte", r["etat"] == "en cours" and np.isnan(r["brier"]))
    r = papier.evaluer_scenario({**sc, "p_haussier": "10"}, B, tot)
    verifier("scénario : total différent de 100 % refusé", r["etat"].startswith("ligne illisible"))
    r = papier.evaluer_scenario({**sc, "cree_utc": "2024-01-01T08:00", "p_baissier": "0.2", "p_neutre": "0.3",
                                 "p_haussier": "0.5"}, B, pd.Timestamp("2024-01-01T08:30", tz="UTC"))
    verifier("scénario : haussier, probabilités en fractions acceptées", r["etat"] == "résolu" and r["issue"] == "haussier"
             and proche(r["p_issue"], 0.5), str(r))
    S = [{"cree": pd.Timestamp(f"2024-01-{j:02d}", tz="UTC"), "echeance": f"2024-01-{j + 7:02d} 00:00"} for j in (1, 3, 8, 20)]
    verifier("scénarios : prévisions indépendantes comptées sans recouvrement", papier.independantes(S) == 3)


def test_papier_v3():
    import alertes
    import regles
    base = {"id": "T", "source": "test", "risque_eur": "2.5", "zone_bas": "", "zone_haut": "", "niveau": "",
            "entree": "", "obj1": "", "expire_utc": "2024-01-03T00:00", "sortie_utc": "2024-01-04T00:00"}
    B = bougies([(100, 101, 99, 100), (100, 103, 100, 102), (102, 102.5, 98, 98.5), (98.5, 99, 93, 94),
                 (94, 95, 93.5, 94), (94, 94, 94, 94), (94, 94, 94, 94)])
    pl = {**base, "cree_utc": "2024-01-01T03:00", "sens": "short", "declencheur": "zone_cloture_4h",
          "zone_bas": "101.5", "zone_haut": "103", "niveau": "99", "stop": "103.5", "obj2": "93.5"}
    # Annulations : jamais rétroactives
    r = papier.evaluer(pl, B, annule=pd.Timestamp("2024-01-01T06:00", tz="UTC"))
    verifier("annulation avant l'entrée", r["etat"] == "annulé avant entrée", r["etat"])
    r = papier.evaluer({**pl, "obj2": "90"}, B, annule=pd.Timestamp("2024-01-01T13:00", tz="UTC"))
    verifier("annulation après l'entrée : sortie à la clôture suivante", r["etat"] == "clos"
             and r["motif"] == "sortie sur annulation" and r["t_sortie"] == "2024-01-01 12:00", f"{r['etat']} {r['motif']} {r['t_sortie']}")
    r = papier.evaluer({**pl, "obj2": "90"}, B, annule=pd.Timestamp("2024-01-01T17:00", tz="UTC"))
    verifier("annulation : jamais avant son heure", r["t_sortie"] == "2024-01-01 16:00", f"{r['etat']} {r['t_sortie']}")
    # Entrée théorique trop éloignée du prix prévu (short prévu à 99,5, ouverture à 98,5 : −1 %)
    r = papier.evaluer({**pl, "entree": "99.5"}, B)
    verifier("entrée à plus de 0,5 % du prix prévu : annulé", r["etat"].startswith("annulé : entrée trop"), r["etat"])
    r = papier.evaluer({**pl, "entree": "98.9"}, B)
    verifier("entrée à moins de 0,5 % : pris", r["etat"] == "clos", r["etat"])
    # Condition de financement, vérifiée à l'heure du déclenchement (12 h)
    t12 = np.datetime64("2024-01-01T12:00")
    fin_pos = pd.Series([0.01], index=[t12])
    fin_neg = pd.Series([-0.01], index=[t12])
    fin_vieux = pd.Series([0.01], index=[np.datetime64("2024-01-01T08:00")])
    c = {**pl, "condition_financement": "positif_ou_nul"}
    verifier("condition de financement remplie", papier.evaluer(c, B, fin_h=fin_pos)["etat"] == "clos")
    r = papier.evaluer(c, B, fin_h=fin_neg)
    verifier("condition de financement non remplie : abandonné", r["etat"].startswith("abandonné"), r["etat"])
    r = papier.evaluer(c, B, fin_h=fin_vieux)
    verifier("financement pas encore publié : en attente", "en attente de donnée" in r["etat"], r["etat"])
    r = papier.evaluer(c, B, fin_h=pd.Series([0.01, 0.01], index=[np.datetime64("2024-01-01T08:00"), np.datetime64("2024-01-01T20:00")]))
    verifier("financement inconnu au déclenchement : abandonné", r["etat"].startswith("abandonné : financement inconnu"), r["etat"])
    # Plan de règle : stop et objectif en pourcentage de l'entrée réelle
    pr = {"id": "S4-x", "cree_utc": "2024-01-01T07:30", "sens": "short", "declencheur": "immediat", "stop_pct": "0.04",
          "obj_pct": "0.05", "duree_h": "168", "expire_utc": "2024-01-01T13:30", "risque_eur": "2.5"}
    r = papier.evaluer(pr, B)
    verifier("plan de règle : entrée, stop et objectif relatifs", r["t_entree"] == "2024-01-01 08:00"
             and proche(r["stop_calcule"], 102 * 1.04) and proche(r["obj2_calcule"], 102 * 0.95) and r["motif"] == "objectif",
             f"{r['etat']} {r['motif']}")
    r = papier.evaluer({**pr, "cree_utc": "2024-01-01T21:00", "expire_utc": "2024-01-01T23:00"}, B)
    verifier("plan de règle : expiré si aucune bougie avant l'expiration", r["etat"] == "expiré sans entrée", r["etat"])
    # Empreintes
    e1 = papier.empreinte({"id": "P1", "stop": "100", "note": "x"})
    verifier("empreinte : colonne vide ajoutée sans effet", e1 == papier.empreinte({"id": "P1", "stop": "100", "note": "x", "cond": ""}))
    verifier("empreinte : valeur changée détectée", e1 != papier.empreinte({"id": "P1", "stop": "101", "note": "x"}))
    # Paliers des bilans
    verifier("paliers des bilans", papier.paliers_atteints(29) == [] and papier.paliers_atteints(30) == [30]
             and papier.paliers_atteints(149) == [30, 60, 100] and papier.paliers_atteints(150) == [30, 60, 100, 150]
             and papier.prochain_palier(0) == 30 and papier.prochain_palier(100) == 150)
    jours_ = pd.date_range("2024-01-01", periods=30, freq="12D").strftime("%Y-%m-%d %H:%M")
    bon = papier.bilans(pd.DataFrame({"t_entree": jours_, "R": [1.0, 0.5, 0.8] * 10}))
    peu = papier.bilans(pd.DataFrame({"t_entree": pd.date_range("2024-01-01", periods=30, freq="D").strftime("%Y-%m-%d %H:%M"),
                                      "R": [1.0] * 30}))
    verifier("bilan favorable à 30 plans", len(bon) == 1 and bon[0]["verdict"] == "favorable", str(bon))
    verifier("bilan : moins de 10 épisodes, pas de conclusion", peu[0]["verdict"].startswith("épisodes insuffisants"), str(peu))
    # Supports majeurs et condition du short
    n_ = 1500
    cl = np.r_[np.linspace(100, 200, n_ - 3), [150, 140, 145]]
    Js = pd.DataFrame({"date": pd.date_range("2020-01-01", periods=n_, freq="D").strftime("%Y-%m-%d"),
                       "cloture": cl, "bas": cl * 0.99})
    Js["mm200s"] = Js["cloture"].rolling(1400).mean()
    Js["mm200"] = Js["cloture"].rolling(200).mean()
    s_ = regles.supports_majeurs(Js)
    etats = {x["nom"]: x["etat"] for x in s_["lignes"]}
    verifier("supports : moyenne 200 jours cassée, retournement exclu", etats["Moyenne 200 jours"] == "cassé"
             and s_["long_retournement"][0] is False, str(etats))
    Js2 = Js.copy()
    Js2.loc[Js2.index[-1], "cloture"] = 196.0      # reprise au-dessus de la moyenne 200 jours
    s2 = regles.supports_majeurs(Js2)
    verifier("supports : reprise en clôture reconnue", {x["nom"]: x["etat"] for x in s2["lignes"]}["Moyenne 200 jours"] == "repris")
    verifier("condition du short : active seulement si les trois", regles.condition_short({"pose": [1]}, -0.01, 10)[0] is True
             and regles.condition_short({"pose": [1]}, 0.01, 10)[0] is False and regles.condition_short({"pose": []}, -0.01, 10)[0] is False
             and regles.condition_short({"pose": [1]}, None, 10)[0] is None)
    # Alertes : simulation, une seule fois par événement
    sim_ = alertes.Simulation()
    x = {"id": "P9", "sens": "short", "etat": "déclenché, entrée à la prochaine bougie", "t_declenche": "2030-01-01 00:00",
         "entree_prevue": "63100", "stop": "64900", "obj1": "62000", "obj2": "59500", "risque_eur": "2.5", "detail": ""}
    titre, corps = alertes.corps_entree(x, 1.1, 63000.0, pd.Timestamp("2030-01-01T00:20", tz="UTC"))
    verifier("alerte : titre et ordres", "P9 déclenché" in titre and "marge isolée" in corps and "0,5 %" in corps
             and outils.prix(63100, 1.1) in corps and "@valentexi" in corps, titre)
    xr = {"id": "S4-2030-01-01", "sens": "short", "etat": "ouvert", "t_entree": "2030-01-01 00:00",
          "prix_entree": "58862", "stop": "", "obj2": "", "stop_calcule": "61216.5", "obj2_calcule": "55036",
          "risque_eur": "2.5", "registre": "regle", "strategie": "S4", "detail": ""}
    titre_r, corps_r = alertes.corps_entree(xr, 1.1, 58900.0, pd.Timestamp("2030-01-01T00:20", tz="UTC"))
    verifier("alerte : plan d'une règle signalé comme étalon",
             "règle S4" in titre_r and "règle mécanique" in corps_r and outils.prix(61216.5, 1.1) in corps_r
             and "(exemple)" in corps_r, titre_r)


# -------------------------------------------------------------- 4. collecte
class Reponse:
    def __init__(self, data=None, text="", content=b""):
        self._data, self.text, self.content, self.status_code = data, text, content, 200

    def json(self):
        return self._data


def historique(jours=1750, graine=7):
    """Historique artificiel heure par heure, avec phases de hausse et de baisse."""
    rng = np.random.default_rng(graine)
    fin = pd.Timestamp(dt.datetime.now(dt.timezone.utc)).tz_convert(None).floor("h")
    n = jours * 24
    t = pd.date_range(end=fin - pd.Timedelta(hours=1), periods=n, freq="h")
    derive = np.where((np.arange(n) // (300 * 24)) % 2 == 0, 0.00011, -0.00008)
    c = 5000 * np.exp(np.cumsum(rng.normal(derive, 0.0075)))
    o = np.concatenate([[c[0]], c[:-1]])
    h = np.maximum(o, c) * (1 + np.abs(rng.normal(0, 0.002, n)))
    b = np.minimum(o, c) * (1 - np.abs(rng.normal(0, 0.002, n)))
    H = pd.DataFrame({"t": t, "o": o, "h": h, "l": b, "c": c})
    H["ts"] = (H["t"] - pd.Timestamp("1970-01-01")) // pd.Timedelta(seconds=1)
    H["jour"] = H["t"].dt.strftime("%Y-%m-%d")
    g = H.groupby("jour")
    J = pd.DataFrame({"o": g["o"].first(), "h": g["h"].max(), "l": g["l"].min(), "c": g["c"].last(),
                      "n": g["o"].count()}).reset_index()
    J = J[J["n"] == 24].reset_index(drop=True)
    var7 = J["c"].pct_change(7).fillna(0).to_numpy()
    J["peur"] = np.clip(50 + var7 * 250 + rng.normal(0, 8, len(J)), 3, 97).astype(int)
    return H, J


H1, JOURS = historique()
DATES = [dt.date.fromisoformat(d) for d in JOURS["jour"]]
AUJ = dt.datetime.now(dt.timezone.utc).date()
KRAKEN_ECART = 1.0005      # le contrat Kraken cote un peu différemment du comptant : l'écart rend les deux sources distinguables


def ts(d: dt.date) -> int:
    return int(dt.datetime(d.year, d.month, d.day, tzinfo=dt.timezone.utc).timestamp())


def faux_get(url, params=None, **_):
    params = params or {}
    if "coinbase" in url:   # [temps, bas, haut, ouverture, clôture, volume], récent d'abord
        if params["granularity"] == 3600:
            t0 = pd.Timestamp(params["start"]).tz_convert(None)
            t1 = pd.Timestamp(params["end"]).tz_convert(None)
            x = H1[(H1["t"] >= t0) & (H1["t"] <= t1)]
            return Reponse([[int(a), l, h, o, c, 10.0] for a, l, h, o, c in
                            zip(x["ts"], x["l"], x["h"], x["o"], x["c"])][::-1])
        d0, d1 = params["start"][:10], params["end"][:10]
        x = JOURS[(JOURS["jour"] >= d0) & (JOURS["jour"] <= d1)]
        lignes = [[ts(dt.date.fromisoformat(j)), l, h, o, c, 1000.0] for j, l, h, o, c in
                  zip(x["jour"], x["l"], x["h"], x["o"], x["c"])]
        if d1 >= AUJ.isoformat():   # bougie du jour, incomplète : doit être écartée
            lignes.append([ts(AUJ), 1.0, 1.0, 1.0, 1.0, 1.0])
        return Reponse(lignes[::-1])
    if "eurofxref" in url:
        csv = "Date,USD,JPY,\n" + "\n".join(
            f"{d.isoformat()},{1.10 + 0.0001 * (i % 50):.4f},160.0," for i, d in list(enumerate(DATES))[::-1]
            if d.weekday() < 5)
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr("eurofxref-hist.csv", csv)
        return Reponse(content=buf.getvalue())
    if "historicalfundingrates" in url:
        rates = []
        for d in DATES[-370:] + [AUJ]:
            for hh in range(24 if d != AUJ else 3):
                rates.append({"timestamp": f"{d.isoformat()}T{hh:02d}:00:00Z", "fundingRate": 1.3,
                              "relativeFundingRate": 0.0000125 if d.day % 5 else -0.00002})
        return Reponse({"result": "success", "serverTime": "x", "rates": rates})
    if "get_funding_rate_history" in url:
        t0, t1 = params["start_timestamp"] // 1000, params["end_timestamp"] // 1000
        x = H1[(H1["ts"] >= t0) & (H1["ts"] <= t1) & (H1["jour"] >= DATES[500].isoformat())]   # pas d'historique avant
        return Reponse({"jsonrpc": "2.0", "result": [
            {"timestamp": int(a) * 1000, "index_price": 1.0, "prev_index_price": 1.0, "interest_8h": 0.0001,
             "interest_1h": 0.00001 if int(a) // 86400 % 7 else -0.00003} for a in x["ts"]][-744:]})
    if "get_book_summary_by_currency" in url:
        e1 = (AUJ + dt.timedelta(days=12)).strftime("%d%b%y").upper().lstrip("0")
        e2 = (AUJ + dt.timedelta(days=200)).strftime("%d%b%y").upper()
        return Reponse({"jsonrpc": "2.0", "result": [
            {"instrument_name": f"BTC-{e1}-75000-P", "open_interest": 300.0, "volume": 30.0},
            {"instrument_name": f"BTC-{e1}-70000-C", "open_interest": 500.0, "volume": 20.0},
            {"instrument_name": f"BTC-{e1}-80000-C", "open_interest": 100.0, "volume": 10.0},
            {"instrument_name": f"BTC-{e2}-90000-C", "open_interest": 50.0, "volume": 0.0},
            {"instrument_name": "BTC-PERPETUAL", "open_interest": 1.0, "volume": 1.0}]})
    if url.endswith("/instruments"):
        paliers = [{"contracts": 0, "initialMargin": 0.1, "maintenanceMargin": 0.05},
                   {"contracts": 30000000, "initialMargin": 0.2, "maintenanceMargin": 0.1}]
        return Reponse({"result": "success", "instruments": [
            {"symbol": "PF_ETHUSD"},
            {"symbol": "PF_XBTUSD", "maxPositionSize": 1200, "maxRelativeFundingRate": 0.005, "feeScheduleUid": "u1",
             "marginLevels": [{"contracts": 0, "initialMargin": 0.01, "maintenanceMargin": 0.005}],
             "marginSchedules": {"europa": {"retail": paliers, "professional": paliers}}}]})
    if url.endswith("/feeschedules"):
        return Reponse({"feeSchedules": [{"uid": "u1", "tiers": [{"makerFee": 0.02, "takerFee": 0.05, "usdVolume": 0},
                                                                  {"makerFee": 0.015, "takerFee": 0.04, "usdVolume": 1e5}]}]})
    if "charts/v1" in url:   # contrat Kraken : temps en millisecondes, prix en texte, 1000 bougies au plus par appel
        x = H1[(H1["ts"] >= params["from"]) & (H1["ts"] <= params["to"])]
        lot = x.iloc[:1000]
        return Reponse({"candles": [{"time": int(a) * 1000, "open": f"{o * KRAKEN_ECART:.4f}", "high": f"{h * KRAKEN_ECART:.4f}",
                                     "low": f"{l * KRAKEN_ECART:.4f}", "close": f"{c * KRAKEN_ECART:.4f}", "volume": "12.5"}
                                    for a, o, h, l, c in zip(lot["ts"], lot["o"], lot["h"], lot["l"], lot["c"])],
                        "more_candles": len(x) > 1000})
    if "tickers/PF_XBTUSD" in url:
        return Reponse({"result": "success", "ticker": {
            "symbol": "PF_XBTUSD", "markPrice": 71410.18, "openInterest": 2568.4497, "vol24h": 6303.05,
            "relativeFundingRate": 0.000015378041666667, "relativeFundingRatePrediction": 0.000012484875}})
    if "public/ticker" in url:
        return Reponse({"result": {"open_interest": 1.2e9, "funding_8h": 0.00004}})
    if "get_volatility_index_data" in url:
        lignes = [[ts(d) * 1000, 40.0, 41.0, 39.0, 40.5] for d in DATES[-900:]
                  if params["start_timestamp"] <= ts(d) * 1000 <= params["end_timestamp"]]
        page, reste = lignes[-500:], lignes[:-500]   # deux pages, pour tester la suite
        return Reponse({"jsonrpc": "2.0", "result": {"data": page, "continuation": reste[-1][0] if reste else None}})
    if "alternative.me" in url:
        return Reponse({"name": "Fear and Greed Index", "metadata": {"error": None}, "data": [
            {"value": str(v), "value_classification": "x", "timestamp": str(ts(d))}
            for d, v in list(zip(DATES, JOURS["peur"]))[::-1]]})
    if "treasury.gov" in url:
        annee = int(url.split("daily-treasury-rates.csv/")[1][:4])
        if "real_yield" in url:
            raise RuntimeError("HTTP 404 simulé")   # une série en échec ne doit pas bloquer les autres
        lignes = [f"{d.strftime('%m/%d/%Y')},4.10,4.88,4.98,{5.0 + 0.3 * np.sin(i / 40):.2f},5.47"
                  for i, d in list(enumerate(DATES))[::-1] if d.year == annee and d.weekday() < 5]
        return Reponse(text='Date,"1 Mo","2 Yr","5 Yr","10 Yr","30 Yr"\n' + "\n".join(lignes))
    if "cboe.com" in url:
        lignes = [f"{d.strftime('%m/%d/%Y')},18.0,19.0,17.5,{18 + 9 * np.sin(i / 25):.2f}"
                  for i, d in enumerate(DATES) if d.weekday() < 5]
        lignes.append(f"{AUJ.strftime('%m/%d/%Y')},1,1,1,99.0")   # séance du jour : doit être écartée
        return Reponse(text="DATE,OPEN,HIGH,LOW,CLOSE\n" + "\n".join(lignes))
    if "finance.yahoo.com" in url:
        if "MNDY" in url:
            raise RuntimeError("HTTP 429 simulé")   # un titre en échec ne bloque pas les autres
        suit_btc = any(s in url for s in ("MSTR", "IREN", "CLSK", "SOL"))
        cours = dict(zip(JOURS["jour"], JOURS["c"]))
        jours = [d for d in DATES if (d.weekday() < 5 or "SOL" in url) and ts(d) >= params["period1"]]
        if suit_btc:   # actif qui amplifie le BTC d'un facteur 1,5
            vals = [float(cours[d.isoformat()]) ** 1.5 for d in jours]
        else:
            vals = [None if k % 61 == 0 else 25000.0 + 40 * np.sin(k / 9) + k for k in range(len(jours))]
        return Reponse({"chart": {"error": None, "result": [{
            "timestamp": [ts(d) + 52200 for d in jours], "indicators": {"quote": [{"close": vals}]}}]}})
    if "fredgraph" in url:
        raise RuntimeError("FRED ne répond pas (simulé)")
    if "coinmetrics" in url:
        m = params["metrics"]
        if m in ("FlowInExNtv", "FlowOutExNtv"):
            raise RuntimeError("HTTP 403 simulé")   # métriques absentes de l'offre gratuite
        data = []
        for i, d in enumerate(DATES):
            if d.isoformat() < params["start_time"]:
                continue
            x = {"asset": "btc", "time": f"{d.isoformat()}T00:00:00.000000000Z", f"{m.split(',')[0]}-status": "reviewed"}
            for k in m.split(","):
                x[k] = str({"PriceUSD": JOURS["c"][i], "CapMVRVCur": 0.8 + 2.6 * (0.5 + 0.5 * np.sin(i / 120)),
                            "SplyExNtv": 2.5e6 * (1 + 0.05 * np.sin(i / 60))}.get(k, 1.0))
            data.append(x)
        return Reponse({"data": data})
    raise RuntimeError(f"URL non prévue dans le test : {url}")


def etat():
    return json.load(open(outils.chemin("etat.json"), encoding="utf-8"))["sources"]


def test_collecte():
    collecte.get = faux_get
    collecte.time.sleep = lambda *_: None
    code = collecte.main()
    e = etat()
    verifier("collecte : code 0 et 14 sources ok", code == 0 and len(e) == 14 and all(x["ok"] for x in e.values()),
             str({k: v["note"] for k, v in e.items() if not v["ok"]}))
    hk = outils.lire("h1_kraken.csv")
    der = H1.iloc[-1]
    verifier("contrat Kraken : 60 jours d'heures, pagination, dernière heure terminée",
             hk is not None and 59 * 24 <= len(hk) <= 60 * 24 + 1 and hk["date"].is_unique
             and hk["date"].iloc[-1] == der["t"].strftime("%Y-%m-%d %H:%M")
             and proche(hk["cloture"].iloc[-1], der["c"] * KRAKEN_ECART, 1e-3)
             and proche(hk["bas"].iloc[-1], der["l"] * KRAKEN_ECART, 1e-3), str(None if hk is None else len(hk)))
    n_hk = len(hk)
    collecte.main()
    verifier("contrat Kraken : relance sans doublon", len(outils.lire("h1_kraken.csv")) == n_hk)

    p = outils.lire("btc_jour.csv")
    verifier("prix : jours complets, bougie du jour écartée", len(p) == len(DATES) and p["date"].max() == DATES[-1].isoformat())
    verifier("prix : colonnes dans le bon ordre", proche(p["haut"].iloc[-1], JOURS["h"].iloc[-1], 1e-3)
             and proche(p["bas"].iloc[-1], JOURS["l"].iloc[-1], 1e-3))
    verifier("prix : euros partout", p["cloture_eur"].notna().all()
             and proche(p["cloture_eur"].iloc[-1], p["cloture"].iloc[-1] / p["eurusd"].iloc[-1], 1e-6))

    h4 = outils.lire_h4()
    attendu = H1.assign(b=H1["ts"] // 14400).groupby("b").agg(o=("o", "first"), h=("h", "max"), l=("l", "min"),
                                                                 c=("c", "last"), n=("o", "count"))
    complet = attendu[(attendu.index + 1) * 14400 <= dt.datetime.now(dt.timezone.utc).timestamp()]
    verifier("4 heures : nombre de bougies", len(h4) == len(complet), f"{len(h4)} / {len(complet)}")
    k = complet.iloc[-5]
    x = h4[h4["date"] == pd.to_datetime(complet.index[-5] * 14400, unit="s").strftime("%Y-%m-%d %H:%M")].iloc[0]
    verifier("4 heures : agrégation exacte", proche(x["ouverture"], k["o"], 1e-3) and proche(x["haut"], k["h"], 1e-3)
             and proche(x["bas"], k["l"], 1e-3) and proche(x["cloture"], k["c"], 1e-3))
    verifier("4 heures : calées sur 0, 4, 8... h UTC, un fichier par mois",
             set(h4["date"].str[11:]) == {"00:00", "04:00", "08:00", "12:00", "16:00", "20:00"}
             and len(os.listdir(outils.chemin("h4"))) > 50)

    h1 = outils.lire("h1_recent.csv")
    verifier("heures récentes : 75 jours au plus, heures terminées", 59 * 24 <= len(h1) <= 75 * 24 + 1
             and h1["date"].is_unique and h1["date"].max() == H1["t"].iloc[-1].strftime("%Y-%m-%d %H:%M"), str(len(h1)))

    f = outils.lire("financement_kraken.csv")
    verifier("financement Kraken : jour incomplet écarté, 0,01 % par 8 h",
             f["date"].max() == DATES[-1].isoformat() and (f["releves"] == 24).all()
             and proche(f["taux_8h_pct"].max(), 0.01, 1e-9))
    fd = outils.lire("financement_deribit.csv")
    verifier("financement Deribit : historique paginé", len(fd) > 1000 and fd["date"].is_unique and fd["date"].min() == DATES[500].isoformat()
             and proche(fd["cumul_jour_pct"].max(), 0.024, 1e-9), f"{len(fd)} jours")

    der = outils.lire("derives_instantane.csv").iloc[-1]
    verifier("options : rapport puts/calls", proche(der["options_puts_calls_oi"], 300 / 650, 1e-9)
             and proche(der["options_puts_calls_volume"], 1.0, 1e-9))
    verifier("options : échéance principale et max pain", proche(der["options_echeance_max_pain_usd"], 70000.0)
             and der["options_echeance"] == (AUJ + dt.timedelta(days=12)).isoformat(), str(der["options_echeance_max_pain_usd"]))
    verifier("dérivés et options sur la même ligne", proche(der["kraken_financement_8h_pct"], 0.000015378041666667 * 800, 1e-9))

    kc = outils.lire("kraken_contrat.csv").iloc[-1]
    verifier("contrat Kraken : barème Europe", proche(kc["marge_initiale"], 0.1) and proche(kc["marge_maintenance"], 0.05)
             and proche(kc["levier_max"], 10) and proche(kc["frais_preneur_pct"], 0.05))

    m = outils.lire("macro.csv")
    verifier("macro : séries présentes, échec partiel signalé", {"taux_10ans", "vix", "nasdaq100", "dxy"} <= set(m.columns)
             and "taux_reel_10ans" not in m.columns and "taux_reel_10ans" in e["macro"]["note"]
             and m["date"].max() < AUJ.isoformat())
    o = outils.lire("onchain.csv")
    verifier("onchain : sans colonne d'état", not any("-status" in c for c in o.columns) and "btc_sur_plateformes" in o.columns)

    be = pd.read_csv(outils.chemin("betas.csv"))
    b = be.set_index("actif")
    verifier("bêtas : actif qui amplifie le BTC de 1,5", abs(b.loc["Strategy (MSTR)", "beta_90j"] - 1.5) < 0.1
             and b.loc["Strategy (MSTR)", "correlation_90j"] > 0.95, f"{b.loc['Strategy (MSTR)', 'beta_90j']:.2f}")
    verifier("bêtas : actif sans lien", abs(b.loc["Microsoft", "beta_90j"]) < 0.3 and "Monday.com" not in b.index
             and "MNDY" in e["actifs"]["note"])

    verifier("fraîcheur : nature et âge de chaque source", all(x["fraicheur"].startswith("à jour") for x in e.values())
             and e["macro"]["nature"] == "différée" and e["options"]["nature"] == "instantanée"
             and e["prix"]["age_jours"] == 1, str({k: v["fraicheur"] for k, v in e.items() if not v["fraicheur"].startswith("à jour")}))
    texte = open(outils.chemin("dernier.md"), encoding="utf-8").read()
    verifier("relevé : sections nouvelles", all(s in texte for s in (
        "bougies de 4 heures", "Contrat perpétuel Kraken", "croisée par défaut", "Liens avec le Bitcoin",
        "toutes les sources sont à jour", "max pain", "€ (")))
    verifier("relevé : pas de valeur manquante affichée", re.search(r"\bnan\b", texte.lower()) is None)
    verifier("relevé : financement en direct et lecture mécanique", all(s_ in texte for s_ in (
        "Financement Kraken en direct", "les longs paient les shorts", "Biais mécanique à la clôture",
        "Supports majeurs", "Long de retournement :", "Condition éliminatoire du short")), texte[texte.find("## Dérivés"):][:300])
    fh = outils.lire("financement_kraken_h.csv")
    verifier("financement horaire enregistré", fh is not None and len(fh) > 24 * 100 and fh["date"].is_unique
             and proche(fh["taux_8h_pct"].iloc[0], 0.0000125 * 800) or proche(fh["taux_8h_pct"].iloc[0], -0.00002 * 800))

    # Deuxième lancement : rien n'est perdu, rien n'est dupliqué
    noms = ("btc_jour.csv", "financement_kraken.csv", "financement_deribit.csv", "dvol.csv", "macro.csv",
            "peur_avidite.csv", "onchain.csv", "eurusd.csv", "actifs.csv", "kraken_contrat.csv", "derives_instantane.csv")
    avant = {n: len(outils.lire(n)) for n in noms} | {"h4": len(outils.lire_h4())}
    collecte.main()
    apres = {n: len(outils.lire(n)) for n in noms} | {"h4": len(outils.lire_h4())}
    verifier("2e lancement : mêmes fichiers, pas de doublon", avant == apres and outils.lire_h4()["date"].is_unique,
             str({k: (avant[k], apres[k]) for k in avant if avant[k] != apres[k]}))

    # Pannes : une source secondaire, puis Coinbase
    def panne(url, params=None, **k):
        if "alternative.me" in url or "get_book_summary" in url:
            raise RuntimeError("panne simulée")
        return faux_get(url, params, **k)

    collecte.get = panne
    code = collecte.main()
    e = etat()
    texte = open(outils.chemin("dernier.md"), encoding="utf-8").read()
    verifier("panne secondaire : lancement réussi, anomalie affichée", code == 0 and not e["peur_avidite"]["ok"]
             and not e["options"]["ok"] and "2 source(s) en échec ou en retard" in texte
             and len(outils.lire("peur_avidite.csv")) == apres["peur_avidite.csv"])

    def sans_coinbase(url, params=None, **k):
        if "coinbase" in url:
            raise RuntimeError("panne simulée")
        if "api.kraken.com" in url:
            if params["interval"] == 240:
                x = H1.assign(b=H1["ts"] // 14400).groupby("b").agg(o=("o", "first"), h=("h", "max"), l=("l", "min"),
                                                                      c=("c", "last")).iloc[-720:]
                return Reponse({"error": [], "result": {"XXBTZUSD": [
                    [int(b_) * 14400, str(r.o), str(r.h), str(r.l), str(r.c), "0", "1.0", 5] for b_, r in x.iterrows()],
                    "last": 1}})
            return Reponse({"error": [], "result": {"XXBTZUSD": [
                [ts(dt.date.fromisoformat(j)), str(o_), str(h_), str(l_), str(c_), "0", "12.5", 10]
                for j, o_, h_, l_, c_ in zip(JOURS["jour"], JOURS["o"], JOURS["h"], JOURS["l"], JOURS["c"])][-720:],
                "last": 1}})
        return faux_get(url, params, **k)

    collecte.get = sans_coinbase
    code = collecte.main()
    e = etat()
    verifier("secours Kraken : prix et 4 heures", code == 0 and "secours Kraken" in e["prix"]["note"]
             and "secours Kraken" in e["h4"]["note"] and len(outils.lire_h4()) == apres["h4"])
    collecte.get = faux_get
    collecte.main()


# -------------------------------------------------------- 5. bout en bout
def test_backtest():
    code = backtest.main()
    texte = open(os.path.join(outils.RAPPORT, "backtest.md"), encoding="utf-8").read()
    trades = pd.read_csv(os.path.join(outils.RAPPORT, "trades.csv"))
    verifier("backtest : rapport écrit", code == 0 and len(texte) > 4000)
    presentes = set(trades["regle"])
    verifier("backtest : règles journalières et configurations 4 h", {"L0", "L1", "L4", "S0", "A-L", "A-S", "C-L", "C-S",
                                                                       "D-S", "B-L-mm200", "B-S-mm50"} <= presentes,
             str(sorted(presentes)))
    verifier("backtest : pertes au stop bornées", trades["R"].min() > -4 and trades["R"].max() < 3,
             f"{trades['R'].min():.2f} à {trades['R'].max():.2f}")
    verifier("backtest : entrée avant la sortie", (trades["t_entree"] <= trades["t_sortie"]).all())
    verifier("backtest : financement réel sur une partie seulement", 0 < trades["R_fin"].notna().mean() < 1,
             f"{trades['R_fin'].notna().mean():.2f}")
    verifier("backtest : sections attendues", all(s in texte for s in (
        "## En bref", "Intervalle à 95 %", "pseudo hors échantillon", "biais mécanique", "Sensibilité à la liquidité",
        "Avec financement réel", "Suivi de tendance", "Test global", "SPA de Hansen",
        "Résultats par régime de marché", "avec filtres de régime", "Classement des stratégies",
        "Gestion du risque")))
    verifier("backtest : verdict global en tête", "N'A DÉMONTRÉ D'AVANTAGE" in texte.split("## Comment lire")[0]
             or "dépasse le hasard des tests multiples" in texte.split("## Comment lire")[0])
    verifier("backtest : pas de 'nan' dans le rapport", re.search(r"\bnan\b", texte.lower()) is None)
    hors_classement = texte.split("## Classement des stratégies")[0] + texte.split("## Classement des stratégies")[1].split("\n## ", 1)[-1]
    import json
    man = json.load(open(os.path.join(outils.RAPPORT, "manifeste_backtest.json"), encoding="utf-8"))
    verifier("manifeste : identifiant, paramètres, graine, données et empreinte du résultat",
             len(man["identifiant"]) == 12 and man["parametres"]["statistiques"]["graine"] == 0
             and "glissement_ordres_marche" in man["parametres"]["execution"] and len(man["donnees"]) >= 5
             and man["empreinte_resultat"] == __import__("manifeste").empreinte_texte(texte)
             and man["identifiant"] in texte.split("\n")[2])
    backtest.main()
    texte2 = open(os.path.join(outils.RAPPORT, "backtest.md"), encoding="utf-8").read()
    verifier("reproductibilité : deux lancements sur les mêmes données donnent le même rapport",
             texte2.split("\n", 1)[1] == texte.split("\n", 1)[1])
    verifier("backtest : contrôles de fuite propres sur les données de test",
             "Aucune fuite détectée" in texte and "| C-L |" in texte.split("Parité backtest")[1].split("\n\n")[1]
             and all(l.split("|")[3].strip() == "0" for l in texte.split("Parité backtest")[1].split("\n\n")[1].split("\n")[2:]
                     if l.startswith("|")))
    verifier("backtest : aucun verdict « validé »", "validé" not in hors_classement.replace("n'est pas validé", "")
             and ("| validée hors échantillon |" not in texte or "dépasse le hasard des tests multiples" in texte))

    # Aucun regard vers l'avenir : tronquer l'historique ne change aucun trade déjà dénoué
    J, B = backtest.charger()
    complet = {c["id"]: c["trades"] for c in backtest.configurations_h4(J, B)}
    lire0, h40 = backtest.lire, backtest.lire_h4
    coupe_j = J["date"].iloc[-200]
    backtest.lire = lambda nom: (lambda d: None if d is None else d[d["date"] <= coupe_j])(lire0(nom))
    backtest.lire_h4 = lambda: (lambda d: d[d["date"] < coupe_j + " 24"])(h40())
    try:
        J2, B2 = backtest.charger()
        tronque = {c["id"]: c["trades"] for c in backtest.configurations_h4(J2, B2)}
        jour_tr = backtest.trades_jour(J2, B2, (J2["peur"] <= 20).fillna(False), 1)
    finally:
        backtest.lire, backtest.lire_h4 = lire0, h40
    limite = J["date"].iloc[-215]
    n_cmp, identiques = 0, True
    for ident, tr in complet.items():
        a = [(t["t_entree"], round(t["R"], 9)) for t in tr if t["t_sortie"] < limite]
        b = [(t["t_entree"], round(t["R"], 9)) for t in tronque[ident] if t["t_sortie"] < limite]
        n_cmp += len(a)
        identiques &= a == b
    jour_c = backtest.trades_jour(J, B, (J["peur"] <= 20).fillna(False), 1)
    a = [(t["t_entree"], round(t["R"], 9)) for t in jour_c if t["t_sortie"] < limite]
    b = [(t["t_entree"], round(t["R"], 9)) for t in jour_tr if t["t_sortie"] < limite]
    verifier("backtest : aucun regard vers l'avenir", identiques and a == b and n_cmp > 200, f"{n_cmp + len(a)} trades comparés")
    oc = backtest.lire("onchain.csv")
    if oc is not None and "mvrv" in oc.columns:
        brut = dict(zip(oc["date"], oc["mvrv"]))
        veille = (pd.to_datetime(J["date"]) - pd.Timedelta(days=1)).dt.strftime("%Y-%m-%d")
        paires = [(v, brut.get(d)) for v, d in zip(J["mvrv"], veille) if v == v and brut.get(d) is not None]
        verifier("backtest : on-chain du jour J lu à la clôture de J+1 (publication retardée)",
                 len(paires) > 100 and all(proche(a_, b_) for a_, b_ in paires), f"{len(paires)} jours")
    verifier("backtest : biais mécanique borné", J["biais"].dropna().between(-10, 10).all() and J["biais"].notna().sum() > 200)

    # Mode papier de bout en bout
    os.makedirs(os.path.dirname(papier.PLANS), exist_ok=True)
    h4 = outils.lire_h4()
    ref = h4.iloc[-120]
    with open(papier.PLANS, "w", encoding="utf-8") as f_:
        f_.write("id,cree_utc,source,sens,declencheur,zone_bas,zone_haut,niveau,entree,stop,obj1,obj2,expire_utc,"
                 "sortie_utc,risque_eur,biais,note\n")
        f_.write(f"P1,{ref['date'].replace(' ', 'T')},test,long,immediat,,,,,{ref['cloture'] * 0.9},,"
                 f"{ref['cloture'] * 1.2},,{h4.iloc[-100]['date'].replace(' ', 'T')},2.5,0,test\n")
        f_.write(f"P2,{h4.iloc[-3]['date'].replace(' ', 'T')},test,short,cloture_jour,,,1,,2,,0.5,2099-01-01T00:00,,2.5,0,test\n")
        f_.write("P3,pas une date,test,long,immediat,,,,,1,,2,,,2.5,0,ligne abîmée\n")
    code = papier.main()
    res = pd.read_csv(papier.RESULTATS).set_index("id")
    txt = open(os.path.join(outils.RAPPORT, "papier.md"), encoding="utf-8").read()
    verifier("papier : bout en bout", code == 0 and res.loc["P1", "etat"] == "clos" and res.loc["P1", "motif"] == "durée"
             and res.loc["P2", "etat"] == "en attente du déclencheur" and "illisible" in res.loc["P3", "etat"]
             and "CRITÈRE NON ATTEINT" in txt, str(res["etat"].to_dict()))
    reg = pd.read_csv(papier.REGISTRE, dtype=str)
    verifier("registre : chaque plan enregistré une fois", sorted(reg["cle"]) == ["P1", "P2", "P3"])
    verifier("plan enregistré après son entrée : hors critère", res.loc["P1", "compte"] == "non"
             and "après l'entrée" in res.loc["P1", "raison"], str(res.loc["P1", "raison"]))
    # Modifier une ligne enregistrée : anomalie signalée, registre inchangé
    lignes_ = open(papier.PLANS, encoding="utf-8").read().replace("P2,", "P2,", 1).replace(",2099-01-01T00:00,", ",2098-01-01T00:00,")
    open(papier.PLANS, "w", encoding="utf-8").write(lignes_)
    papier.main()
    txt2 = open(os.path.join(outils.RAPPORT, "papier.md"), encoding="utf-8").read()
    reg2 = pd.read_csv(papier.REGISTRE, dtype=str)
    verifier("registre : modification après coup détectée", "P2 : modifiée après enregistrement" in txt2
             and reg2.equals(reg) and os.path.exists(os.path.join(papier.DOSSIER, "anomalies.csv")))
    # Alertes en simulation : rien d'enregistré hors de GitHub Actions
    import alertes
    alertes.main()
    verifier("alertes : simulation sans enregistrement", not os.path.exists(alertes.ALERTES))
    sim_ = alertes.Simulation()
    os.environ["BTC_MAINTENANT"] = str(pd.Timestamp(h4.iloc[-100]["date"]) + pd.Timedelta(hours=10))
    alertes.main(client=sim_)
    verifier("alertes : anomalie du registre signalée", any("registre papier" in e_[1] for e_ in sim_.envois), str(sim_.envois))
    n_envois = len(sim_.envois)
    alertes.main(client=sim_)
    verifier("alertes : pas de doublon", len(sim_.envois) == n_envois, str(len(sim_.envois)))
    del os.environ["BTC_MAINTENANT"]
    # Règle mécanique : inscrite d'office seulement si le signal est actif et frais
    import regles
    J_, _ = backtest.charger()
    b_ = regles.biais_du_jour(J_)
    seuil0 = [dict(r) for r in regles.REGLES_PAPIER]
    debut0 = regles.DEBUT_REGLES
    regles.DEBUT_REGLES = "2000-01-01"
    for r in regles.REGLES_PAPIER:
        r["seuil"] = b_["biais"]                       # force le signal sur la dernière clôture
    os.environ["BTC_MAINTENANT"] = str(pd.Timestamp(b_["date"]) + pd.Timedelta(hours=24, minutes=12))
    papier.main()
    pr_ = pd.read_csv(papier.PLANS_REGLES, dtype=str)
    papier.main()
    pr2 = pd.read_csv(papier.PLANS_REGLES, dtype=str)
    verifier("règles : plans inscrits d'office, une fois", len(pr_) == 2 and len(pr2) == 2
             and set(pr_["regle"]) == {"S4", "L7"}, str(pr_[["id", "cree_utc"]].values.tolist()))
    # Un passage en retard du robot ne décale pas l'étalon : le plan reste daté de la clôture (0 h UTC)
    cloture_ = (pd.Timestamp(b_["date"]) + pd.Timedelta(days=1)).strftime("%Y-%m-%dT%H:%M")
    os.environ["BTC_MAINTENANT"] = str(pd.Timestamp(b_["date"]) + pd.Timedelta(hours=30))
    os.remove(papier.PLANS_REGLES)
    papier.main()
    pr3 = pd.read_csv(papier.PLANS_REGLES, dtype=str)
    verifier("règles : plan daté de la clôture, même inscrit en retard", len(pr3) == 2
             and set(pr_["cree_utc"]) == {cloture_} and set(pr3["cree_utc"]) == {cloture_}
             and pr3[papier.COLONNES_REGLES].equals(pr_[papier.COLONNES_REGLES]), str(pr3["cree_utc"].tolist()))
    os.environ["BTC_MAINTENANT"] = str(pd.Timestamp(b_["date"]) + pd.Timedelta(hours=49))
    os.remove(papier.PLANS_REGLES)
    papier.main()
    verifier("règles : signal trop ancien ignoré", not os.path.exists(papier.PLANS_REGLES))
    del os.environ["BTC_MAINTENANT"]
    regles.DEBUT_REGLES = debut0
    for r, r0 in zip(regles.REGLES_PAPIER, seuil0):
        r["seuil"] = r0["seuil"]
    # Scénarios et bougies du contrat Kraken, de bout en bout
    vieux, recent = h4.iloc[-60], h4.iloc[-3]
    with open(papier.SCENARIOS, "w", encoding="utf-8") as f_:
        f_.write(",".join(papier.COLONNES_SCENARIOS) + "\n")
        f_.write(f"SC1,{vieux['date'].replace(' ', 'T')},test,7,{vieux['cloture'] * 0.5},{vieux['cloture'] * 2},10,80,10,ancien\n")
        f_.write(f"SC2,{recent['date'].replace(' ', 'T')},test,7,{recent['cloture'] * 0.9},{recent['cloture'] * 1.1},40,40,20,récent\n")
    with open(papier.CONFIGURATIONS, "w", encoding="utf-8") as f_:
        f_.write("id,configuration\nP2,C-S\n")
    debut_k = papier.DEBUT_KRAKEN
    papier.DEBUT_KRAKEN = (pd.Timestamp(h4.iloc[-10]["date"])).strftime("%Y-%m-%dT%H:%M")   # P2 après, P1 avant
    try:
        papier.main()
    finally:
        papier.DEBUT_KRAKEN = debut_k
    txt3 = open(os.path.join(outils.RAPPORT, "papier.md"), encoding="utf-8").read()
    res3 = pd.read_csv(papier.RESULTATS, dtype=str).fillna("").set_index("id")
    reg3 = pd.read_csv(papier.REGISTRE, dtype=str)
    l1 = [x for x in txt3.split("\n") if x.startswith("| SC1 ")]
    l2 = [x for x in txt3.split("\n") if x.startswith("| SC2 ")]
    verifier("scénarios : section, résolu et en cours, registre", "## Scénarios à 7 jours" in txt3 and len(l1) == 1
             and "résolu" in l1[0] and "neutre" in l1[0] and "enregistré trop tard" in l1[0] and len(l2) == 1
             and "en cours" in l2[0] and {"scenario:SC1", "scenario:SC2"} <= set(reg3["cle"]), str(l1 + l2))
    verifier("papier : bougies du contrat Kraken pour les plans récents, Coinbase pour les anciens",
             res3.loc["P2", "bougies"] == "contrat Kraken" and res3.loc["P1", "bougies"] == "Coinbase"
             and res3.loc["P2", "configuration"] == "C-S" and "contrat perpétuel Kraken" in txt3
             and "## Par configuration et par jour d'entrée" in txt3, str(res3[["bougies", "configuration"]].to_dict()))
    verifier("papier : plans de Claude séparés avant et après la méthode 3.2",
             "| Claude · créés avant la méthode 3.2 (29 nov. 2026) |" in txt3
             and "| Claude · méthode 3.2 et suivantes (stop d'au moins 1 ATR) |" in txt3)
    return texte, txt


def test_controle_short():
    """Condition éliminatoire du short vérifiée par le robot au déclenchement (20 nov. 2026)."""
    # Journalier : clôture à 100, plus bas des 90 jours précédents à 98,5 (le prix est 1,5 % au-dessus : « posé »)
    n = 120
    dates = [(pd.Timestamp("2023-09-03") + pd.Timedelta(days=i)).strftime("%Y-%m-%d") for i in range(n)]
    J = pd.DataFrame({"date": dates, "cloture": 100.0, "bas": 99.5, "haut": 100.5, "mm200": np.nan})
    J.loc[n - 30, "bas"] = 98.5
    peur = pd.DataFrame({"date": dates + ["2023-12-31", "2024-01-01"], "valeur": [15.0] * (n + 2)})
    t_decl = np.datetime64("2024-01-01T12:00")          # veille : 2023-12-31, dernière ligne de J
    neg = pd.Series([-0.01], index=[t_decl])
    pos = pd.Series([0.01], index=[t_decl])
    actif, det, att = papier.controle_short(J, peur, neg)(t_decl)
    verifier("contrôle du short : posé + financement négatif + peur extrême = active", actif is True and not att, det)
    actif, det, att = papier.controle_short(J, peur, pos)(t_decl)
    verifier("contrôle du short : financement positif = inactive", actif is False and not att, det)
    actif, det, att = papier.controle_short(J, peur.assign(valeur=40.0), neg)(t_decl)
    verifier("contrôle du short : pas de peur extrême = inactive", actif is False, det)
    actif, det, att = papier.controle_short(J.assign(bas=90.0), peur, neg)(t_decl)
    verifier("contrôle du short : loin du support = inactive", actif is False, det)
    actif, det, att = papier.controle_short(J, peur, neg)(np.datetime64("2024-01-03T12:00"))
    verifier("contrôle du short : clôture pas encore collectée = en attente", actif is None and att, det)
    actif, det, att = papier.controle_short(J, peur, None)(t_decl)
    verifier("contrôle du short : financement absent = indéterminée", actif is None and not att, det)
    # Dans evaluer : même plan short qu'au test v3 (déclenché, entrée à 12 h le 1er janvier 2024)
    B = bougies([(100, 101, 99, 100), (100, 103, 100, 102), (102, 102.5, 98, 98.5), (98.5, 99, 93, 94),
                 (94, 95, 93.5, 94), (94, 94, 94, 94), (94, 94, 94, 94)])
    pl = {"id": "T", "source": "test", "risque_eur": "2.5", "cree_utc": "2024-01-01T03:00", "sens": "short",
          "declencheur": "zone_cloture_4h", "zone_bas": "101.5", "zone_haut": "103", "niveau": "99", "entree": "",
          "stop": "103.5", "obj1": "", "obj2": "93.5", "expire_utc": "2024-01-03T00:00", "sortie_utc": "2024-01-04T00:00"}
    def actif_(t):
        return True, "test", False
    def inactif(t):
        return False, "test", False
    def attente(t):
        return None, "test", True
    def inconnu(t):
        return None, "test", False
    r = papier.evaluer(pl, B, controle=actif_, debut_controle="2000-01-01T00:00")
    verifier("short déclenché avec la condition active : abandonné", r["etat"] == "abandonné : condition éliminatoire du short active", r["etat"])
    r = papier.evaluer(pl, B, controle=inactif, debut_controle="2000-01-01T00:00")
    verifier("short déclenché avec la condition inactive : pris", r["etat"] == "clos" and "inactive" in r["detail"], f"{r['etat']} {r['detail']}")
    r = papier.evaluer(pl, B, controle=attente, debut_controle="2000-01-01T00:00")
    verifier("contrôle en attente de donnée : plan en suspens", r["etat"].startswith("déclenché, contrôle"), r["etat"])
    r = papier.evaluer(pl, B, controle=inconnu, debut_controle="2000-01-01T00:00")
    verifier("contrôle indéterminé : abandonné", r["etat"].startswith("abandonné : condition éliminatoire du short indéterminée"), r["etat"])
    r = papier.evaluer(pl, B, controle=actif_)
    verifier("déclenchement antérieur au contrôle : jamais rejugé", r["etat"] == "clos", r["etat"])
    r = papier.evaluer({**pl, "sens": "long", "zone_bas": "93", "zone_haut": "95", "niveau": "94.5", "stop": "90",
                        "obj2": "120"}, B, controle=actif_, debut_controle="2000-01-01T00:00")
    verifier("contrôle du short : sans effet sur un long", not r["etat"].startswith("abandonné"), r["etat"])
    r = papier.evaluer({**pl, "condition_financement": "positif_ou_nul"}, B, fin_h=pd.Series([0.01], index=[np.datetime64("2024-01-01T12:00")]),
                       controle=inactif, debut_controle="2000-01-01T00:00")
    verifier("contrôle du short puis condition de financement : les deux détails gardés",
             r["etat"] == "clos" and "inactive" in r["detail"] and "financement au déclenchement" in r["detail"], r["detail"])
    # Registre : en cas de doublon après fusion de deux passages, la première vue la plus ancienne fait foi
    with tempfile.TemporaryDirectory() as d:
        ancien = papier.REGISTRE
        papier.REGISTRE = os.path.join(d, "registre.csv")
        e = papier.empreinte({"id": "P9"})
        pd.DataFrame([{"cle": "P9", "premiere_vue_utc": "2026-11-18T18:49:13Z", "empreinte": e},
                      {"cle": "P9", "premiere_vue_utc": "2026-11-18T14:52:02Z", "empreinte": e}]).to_csv(papier.REGISTRE, index=False)
        try:
            reg, anom = papier.tenir_registre([("P9", {"id": "P9"})], pd.Timestamp("2026-11-20", tz="UTC"))
        finally:
            papier.REGISTRE = ancien
        verifier("registre : doublon fusionné, la plus ancienne vue fait foi",
                 reg["P9"]["premiere_vue_utc"] == "2026-11-18T14:52:02Z" and not anom, str(reg["P9"]))


def test_largeur_stops():
    B = bougies([(100, 101, 99, 100)] * 20)                     # écart haut-bas constant de 2 : ATR = 2 %
    a = papier.atr_4h(B)
    verifier("ATR de 4 h : 2 % d'un prix de 100", proche(float(a.iloc[-1]), 0.02), f"{a.iloc[-1]:.4f}")
    debut = pd.Timestamp("2024-01-01 00:00")
    verifier("ATR de 4 h : première valeur après 14 bougies closes",
             a.index[0] == debut + pd.Timedelta(hours=4 * papier.ATR_N), str(a.index[0]))
    h1 = pd.DataFrame({"ouverture": 100.0, "haut": 101.0, "bas": 99.0, "cloture": 100.0,
                       "date": [(debut + pd.Timedelta(hours=i)).strftime("%Y-%m-%d %H:%M") for i in range(81)]})
    a1 = papier.atr_4h(sim.barres(h1, None, pas_h=1))           # 81 h : la dernière bougie de 4 h est incomplète
    verifier("ATR depuis des bougies d'une heure, bougies de 4 h complètes seulement",
             proche(float(a1.iloc[-1]), 0.02) and a1.index[-1] == debut + pd.Timedelta(hours=80), str(a1.index[-1]))
    quand = pd.Timestamp("2024-01-05 00:00", tz="UTC")
    r = {"etat": "clos", "sens": "short", "prix_entree": 100.0, "t_entree": "2024-01-03 16:00",
         "t_sortie": "2024-01-04 00:00", "stop_calcule": np.nan}
    d = papier.diagnostic_stop(r, {"stop": "101", "entree": "100"}, B, a, quand)
    verifier("stop de 1 % pour un ATR de 2 % : 0,5 ATR", proche(d["stop_pct"], 0.01) and proche(d["stop_atr"], 0.5),
             f"{d['stop_atr']:.3f}")
    verifier("MFE et MAE en R", proche(d["mfe_R"], 1.0) and proche(d["mae_R"], 1.0), f"{d['mfe_R']} {d['mae_R']}")
    d = papier.diagnostic_stop({**r, "etat": "en attente du déclencheur", "prix_entree": np.nan},
                               {"stop": "104", "entree": "100"}, B, a, quand)
    verifier("plan en attente : entrée prévue et ATR actuel, pas d'excursion",
             proche(d["stop_atr"], 2.0) and d["mfe_R"] != d["mfe_R"], f"{d['stop_atr']}")
    d = papier.diagnostic_stop({**r, "etat": "expiré sans entrée"}, {"stop": "101"}, B, a, quand)
    verifier("plan expiré : pas de diagnostic", d["stop_atr"] != d["stop_atr"])
    d = papier.diagnostic_stop({**r, "sens": "long"}, {"stop": "101"}, B, a, quand)
    verifier("stop du mauvais côté : pas de diagnostic", d["stop_atr"] != d["stop_atr"])


def test_sensibilite_stop():
    B = bougies([(100, 101, 99, 100)] * 20 + [(100, 100.5, 92, 93), (93, 93, 93, 93), (93, 93, 93, 93)])
    a = backtest.atr_barres(B)
    verifier("ATR des barres : connu à la clôture, 2 points", proche(a[19], 2.0) and a[12] != a[12], f"{a[19]}")
    B["atr"] = a
    B["sur200"] = B["sous200"] = B["week_end"] = np.zeros(B["n"], bool)
    t = backtest.trades_h4(B, [(19, 103.0)], -1, k_atr=1.0)        # short, stop à 1 ATR = 2 % au-dessus de 100
    verifier("stop en ATR : distance k x ATR / entrée", len(t) == 1 and proche(t[0]["d"], 0.02)
             and proche(t[0]["k_atr"], 1.0), f"{t[0]['d'] if t else None}")
    s = backtest.trades_h4(B, [(19, 103.0)], -1)                    # stop de structure : 3 %
    verifier("stop de structure inchangé, largeur en ATR notée", len(s) == 1 and proche(s[0]["d"], 0.03)
             and proche(s[0]["k_atr"], 1.5), f"{s[0]['d'] if s else None}")
    verifier("pas d'ATR connu : pas de trade en mode ATR", backtest.trades_h4(B, [(5, 103.0)], -1, k_atr=1.0) == [])
    L = backtest.sensibilite_stop([{"id": "X", "nom": "essai", "sens": -1, "trades": s, "signaux": [(19, 103.0)]}], B)
    verifier("section sensibilité : une ligne par configuration, sans plateau sur 1 trade",
             any(x.startswith("| X essai |") and x.endswith("| non |") for x in L))


def test_qualite():
    import qualite
    d = pd.DataFrame({"date": ["2024-01-01", "2024-01-02", "2024-01-02", "2024-01-05", "2024-01-04"],
                      "ouverture": [10, 10, 10, 10, 10], "haut": [11, 11, 11, 9, 11], "bas": [9, 9, 9, 8, 9],
                      "cloture": [10, 10, 10, 8.5, 10]})
    r = qualite.controler("t", d, "1D", True, 0.4, {})
    verifier("qualité : doublon, désordre, trou et bougie incohérente détectés",
             r["doublons"] == 1 and r["desordre"] == 1 and r["trous"] == 1 and r["incoherences"] == 1
             and r["verdict"] == "anomalie", str({k: r[k] for k in ("doublons", "desordre", "trous", "incoherences")}))
    propre = pd.DataFrame({"date": [f"2024-01-0{i}" for i in range(1, 8)], "valeur": [10, 20, 30, 40, 50, 60, 70]})
    verifier("qualité : série propre", qualite.controler("p", propre, "1D", False, None, {"valeur": (0, 100)})["verdict"] == "ok")
    r = qualite.controler("b", propre.assign(valeur=[10, 20, 30, 140, 50, 60, 70]), "1D", False, None, {"valeur": (0, 100)})
    verifier("qualité : valeur hors bornes", r["hors_bornes"] == {"valeur": 1} and r["verdict"] == "anomalie")
    vieux = propre.drop(index=1)                                  # trou ancien (le 2), pas dans les 3 derniers jours
    verifier("qualité : trou ancien seulement à vérifier", qualite.controler("v", vieux, "1D", False, None, {})["verdict"]
             == "à vérifier")
    verifier("qualité : fichier absent", qualite.controler("a", None, "1D", False, None, {})["verdict"] == "absente")
    h = [f"2024-01-01 {i:02d}:00" for i in range(30)[:24]]
    sp = pd.DataFrame({"date": h, "cloture": [100.0] * 24})
    pe = pd.DataFrame({"date": h, "cloture": [100.1] * 24})
    e = qualite.ecart_marches(sp, pe)
    verifier("qualité : écart perpétuel / comptant", e is not None and proche(e["moyen"], 0.001, 1e-9) and e["heures"] == 24)


def test_tests_multiples():
    jours = pd.date_range("2024-01-01", periods=10, freq="D")
    x = stats.serie_journaliere([{"t_sortie": "2024-01-03 08:00", "R": 1.5}, {"t_sortie": "2024-01-03 20:00", "R": -1.0},
                                 {"t_sortie": "2030-01-01 00:00", "R": 9.0}], jours)
    verifier("série journalière : R cumulé au jour de sortie, hors calendrier ignoré",
             proche(x[2], 0.5) and proche(x.sum(), 0.5), str(x))
    rng = np.random.default_rng(0)
    idx = stats.indices_stationnaires(500, 20, rng)
    suites = np.mean(np.diff(idx) % 500 == 1)
    verifier("bootstrap stationnaire : indices valides, blocs d'environ 20 jours",
             idx.min() >= 0 and idx.max() < 500 and 0.9 < suites < 0.99, f"{suites:.3f}")
    rng = np.random.default_rng(3)
    X = np.zeros((2000, 40))
    for j in range(40):
        k = rng.choice(2000, size=60, replace=False)
        X[k, j] = rng.choice([-1.0, 1.5], size=60, p=[0.6, 0.4])     # espérance nulle
    r = stats.tests_multiples(X, n_tirages=400)
    verifier("tests multiples : 40 règles sans avantage, pas de faux positif", r["p_spa"] > 0.05 and r["p_rc"] > 0.05,
             f"SPA {r['p_spa']:.2f}, RC {r['p_rc']:.2f}")
    k = rng.choice(2000, size=300, replace=False)
    X[:, 7] = 0
    X[k, 7] = rng.choice([-1.0, 1.5], size=300, p=[0.35, 0.65])     # +0,63 R par trade
    r = stats.tests_multiples(X, n_tirages=400)
    verifier("tests multiples : un vrai avantage est détecté et désigné", r["p_spa"] < 0.05 and r["meilleure"] == 7,
             f"SPA {r['p_spa']:.3f}, meilleure {r['meilleure']}")
    X[:, 3] = 0                                                    # une règle sans trade est écartée
    verifier("tests multiples : règle sans trade écartée", stats.tests_multiples(X, n_tirages=50)["regles"] == 39)


def test_regimes():
    n = 1300
    c = np.r_[np.full(650, 100.0), np.full(650, 100.0)]
    ecart = np.r_[np.full(1000, 1.0), np.full(300, 3.0)]              # volatilité qui triple sur la fin
    B = {"o": c, "h": c + ecart, "l": c - ecart, "c": c, "n": n,
         "sur200": np.r_[np.ones(n - 100, bool), np.zeros(100, bool)],
         "sous200": np.r_[np.zeros(n - 100, bool), np.ones(100, bool)], "date": np.array(["x"] * n)}
    B["atr"] = backtest.atr_barres(B)
    g = backtest.regimes_barres(B)
    verifier("régimes : inconnus tant que l'historique manque", (g[:backtest.VOL_FENETRE // 2 - 1] == -1).all())
    verifier("régimes : haussier calme, puis agité quand l'ATR dépasse sa médiane, puis baissier agité",
             g[600] == 0 and g[1100] == 1 and g[-1] == 3, f"{g[600]} {g[1100]} {g[-1]}")
    B["regime"] = g
    verifier("régime d'un trade : celui de la bougie du signal", backtest.regime_trade({"i": 1101}, B) == 1
             and backtest.regime_trade({"i": 0}, B) == -1)
    verifier("régime actuel", backtest.regime_actuel(B)[1] == "baissier agité")


def test_papier_cl_et_classement():
    import regles
    J = pd.DataFrame({"date": ["2024-01-01", "2024-01-02", "2024-01-03"], "cloture": [99.0, 100.0, 104.0],
                      "res20_prec": [101.0, 101.0, 102.0]})
    sig = regles.signal_cassure_resistance(J)
    pl = sig["plan"] if sig else {}
    verifier("C-L : cassure en clôture du plus haut des 20 jours précédents, stop de structure et objectifs en R",
             sig is not None and proche(pl["stop"], 102 * 0.985) and proche(pl["d"], (104 - 100.47) / 104, 1e-3)
             and pl["obj1_r"] == backtest.M1 and pl["obj2_r"] == backtest.M2 and pl["d_max"] == 0.06, str(pl))
    verifier("C-L : pas de signal si la veille était déjà au-dessus",
             regles.signal_cassure_resistance(J.assign(cloture=[99.0, 103.0, 104.0])) is None)
    loin = regles.signal_cassure_resistance(J.assign(cloture=[99.0, 100.0, 120.0]))
    verifier("C-L : stop estimé à plus de 6 % signalé (décidé à l'entrée réelle)", loin is not None and loin["raison"])
    # Mode « objectifs en R » du papier : comme backtest.trades_h4, sur l'entrée réelle
    Bc = bougies([(104, 105, 103.5, 104.5), (104.5, 110, 104, 109.5), (109.5, 113, 109, 112.5), (112.5, 112.5, 112.5, 112.5)])
    base_r = {"id": "CL-r", "regle": "CL", "cree_utc": "2024-01-01T00:00", "sens": "long", "declencheur": "immediat",
              "stop": "100.47", "obj1_r": "1.2", "obj2_r": "2.4", "d_min": "0.015", "d_max": "0.06",
              "sortie_utc": "2024-01-06T00:00", "expire_utc": "2024-01-01T06:00", "risque_eur": "2.5"}
    r = papier.evaluer(base_r, Bc)
    d = (104 - 100.47) / 104
    verifier("papier, objectifs en R : calculés sur l'entrée réelle", r["etat"] == "clos"
             and proche(r["obj2_calcule"], 104 * (1 + 2.4 * d)), f"{r['etat']} {r['obj2_calcule']}")
    verifier("papier, objectifs en R : stop trop loin à l'entrée = annulé",
             papier.evaluer({**base_r, "stop": "97"}, Bc)["etat"] == "annulé : stop trop loin à l'entrée")
    r = papier.evaluer({**base_r, "stop": "103"}, Bc)
    verifier("papier, objectifs en R : stop trop proche ramené à 1,5 %", proche(r["stop_calcule"], 104 * 0.985))
    juste = regles.signal_cassure_resistance(J.assign(cloture=[99.0, 100.0, 102.01]))
    verifier("C-L : distance au stop d'au moins 1,5 %", juste["plan"]["d"] >= 0.015, f"{juste['plan']['d']:.4f}")
    # Plan C-L à niveaux, rejoué en papier (stop et objectifs en dollars, sortie à 5 jours)
    B = bougies([(104, 105, 103.5, 104.5), (104.5, 110, 104, 109.5), (109.5, 113, 109, 112.5), (112.5, 112.5, 112.5, 112.5)])
    plan = {"id": "CL-x", "regle": "CL", "cree_utc": "2024-01-01T00:00", "sens": "long", "declencheur": "immediat",
            "stop": "100.5", "obj1": "108.2", "obj2": "112.4", "sortie_utc": "2024-01-06T00:00",
            "expire_utc": "2024-01-01T06:00", "risque_eur": "2.5", "stop_pct": "", "obj_pct": "", "duree_h": ""}
    r = papier.evaluer(plan, B)
    verifier("C-L en papier : moitié à 1,2 R puis reste à 2,4 R", r["etat"] == "clos" and r["motif"] == "objectif"
             and r["R"] > 1.5, f"{r['etat']} {r['motif']} {r['R']}")
    B["regime"] = np.array([0, 1, 2, 3])
    verifier("régime à la création : dernière bougie de 4 h close",
             papier.regime_a(B, pd.Timestamp("2024-01-01T08:30", tz="UTC")) == backtest.REGIMES[1]
             and papier.regime_a(B, pd.Timestamp("2024-01-01T02:00", tz="UTC")) == "")
    v = [("D-S Short", "pas d'avantage démontré", {}), ("L4 Long", "négatif", {}), ("C-L Long", "pas d'avantage démontré", {}),
         ("A-L Long", "positif mais fragile", {}), ("S4 Short", "candidat, à confirmer en papier", {})]
    pp = {"D-S": {"n": 40, "r": -0.5, "hi": -0.1, "ouverts": 0}, "C-L": {"n": 0, "r": float("nan"), "hi": float("nan"),
                                                                        "ouverts": 1}}
    L = "\n".join(backtest.classer(v, ["C-L"], {"R": {"p_spa": 0.5, "nom": "S4 Short"}}, pp))
    verifier("classement : dégradée, abandonnée, en papier, prometteuse ; jamais validée sans le test global",
             "| D-S Short | pas d'avantage démontré |  | 40 clos, -0,50 R, 0 ouvert(s) | dégradée |" in L
             and "| L4 Long | négatif |  |  | abandonnée |" in L and "| C-L Long | pas d'avantage démontré | oui |" in L
             and "en papier |" in L and "| A-L Long | positif mais fragile |  |  | prometteuse |" in L
             and "| S4 Short | candidat, à confirmer en papier |  |  | prometteuse |" in L and "Aucune stratégie validée" in L)
    L = "\n".join(backtest.classer(v, [], {"R": {"p_spa": 0.01, "nom": "S4 Short"}}, {}))
    verifier("classement : candidat et meilleure au test global = significative au backtest, jamais validée sans papier",
             "| S4 Short | candidat, à confirmer en papier |  |  | significative au backtest |" in L
             and "| validée hors échantillon |" not in L, L)
    ok_p = {"n": 30, "r": 0.4, "lo": 0.05, "hi": 0.8, "episodes": 12, "ouverts": 0}
    L = "\n".join(backtest.classer(v, [], {"R": {"p_spa": 0.5, "nom": "S4 Short"}}, {"C-L": ok_p}))
    verifier("classement : validée hors échantillon par le seul critère papier (30 trades, 10 épisodes, intervalle > 0)",
             "| C-L Long | pas d'avantage démontré |  | 30 clos, +0,40 R, 0 ouvert(s) | validée hors échantillon |" in L, L)
    peu = {**ok_p, "episodes": 8}
    L = "\n".join(backtest.classer(v, [], {"R": {"p_spa": 0.5, "nom": "S4 Short"}}, {"C-L": peu}))
    verifier("classement : moins de 10 épisodes papier, pas validée", "| validée hors échantillon |" not in L
             and "30 clos, +0,40 R, 0 ouvert(s) | en papier |" in L)


def test_risque():
    import risque
    eq = risque.courbe([1, -1, 2], 0.01)
    verifier("risque : capital composé, 1 % par R", proche(eq[-1], 1.01 * 0.99 * 1.02), f"{eq[-1]:.6f}")
    verifier("risque : pire baisse", proche(risque.pire_baisse(np.array([1.1, 0.88, 1.2])), 0.2))
    verifier("risque : jamais sous zéro", risque.courbe([-200], 0.01)[-1] == 0.0)
    jours = risque.plus_longue_baisse_jours(np.array([1.1, 1.0, 1.05, 1.2, 1.1]),
                                            ["2024-01-01", "2024-01-05", "2024-01-10", "2024-01-20", "2024-02-01"])
    verifier("risque : plus longue période sous un sommet", proche(jours, 19.0), f"{jours}")
    verifier("risque : Kelly = m / E[R²]", proche(risque.kelly([2, -1]), 0.5 / 2.5))
    tr = [{"R": r, "d": 0.02, "t_entree": f"2024-0{1 + k // 5}-{1 + (k % 5) * 5:02d}", "t_sortie": f"2024-0{1 + k // 5}-{2 + (k % 5) * 5:02d}"}
          for k, r in enumerate([1.5, -1, -1, 1.5, -1, 2.4, -1, -1, 1.5, -1])]
    a = risque.analyser(tr, niveaux=(0.01, 0.03), n=200)
    n1, n3 = a["niveaux"]
    verifier("risque : plus de risque, baisse plus forte et position plus grosse",
             n3["pire_baisse"] > n1["pire_baisse"] and proche(n1["taille_med"], 0.5) and n3["taille_max"] > 1
             and 0 <= n1["p_ruine"] <= n1["p_baisse"] <= 1, f"{n1['pire_baisse']:.3f} {n3['pire_baisse']:.3f}")
    L = "\n".join(risque.section({"X essai": tr}, n=100))
    verifier("risque : section avec levier signalé", "**X essai**" in L and "⚠ levier" in L and "| 1 % (5 €) |" in L and "| 5 % (25 €) |" in L, L[:200])


def test_audit_bugs():
    """Corrections de l'audit du moteur (30 nov. 2026)."""
    F = sim.FRAIS
    plat = (103, 103, 103, 103)
    # 1. Ordre limite rempli à l'ouverture : la bougie entière suit l'entrée, ses objectifs comptent
    t = sim.simuler(bougies([(99, 105, 98.5, 103), plat]), 0, 1, 97, None, 104, 1, entree=99.0)
    verifier("limite remplie à l'ouverture : objectif de la bougie d'entrée compté", t["motif"] == "objectif"
             and t["j"] == 0 and proche(t["net"], 104 / 99 - 1 - 2 * F), f"{t['motif']} {t['j']}")
    t = sim.simuler(bougies([(99, 105, 96.5, 103), plat]), 0, 1, 97, None, 104, 1, entree=99.0)
    verifier("limite remplie à l'ouverture : stop et objectif dans la bougie, stop compté", t["motif"] == "stop")
    # Rempli en cours de bougie : le stop, au-delà du niveau, est forcément postérieur au remplissage
    t = sim.simuler(bougies([(102, 103, 97, 99), plat]), 0, 1, 98, None, 104, 1, entree=100.0)
    verifier("limite remplie en cours de bougie : stop de la même bougie compté (long)", t["motif"] == "stop"
             and t["j"] == 0 and proche(t["R"], -1.0), f"{t['R']:.4f}")
    t = sim.simuler(bougies([(98, 103, 97.5, 101), plat]), 0, -1, 102, None, 96, 1, entree=100.0)
    verifier("limite remplie en cours de bougie : stop de la même bougie compté (short)", t["motif"] == "stop"
             and t["j"] == 0)
    t = sim.simuler(bougies([(102, 106, 99.5, 103), plat]), 0, 1, 97, None, 105, 1, entree=100.0)
    verifier("limite remplie en cours de bougie : objectif de la même bougie ignoré", t["motif"] == "durée"
             and t["j"] == 1, f"{t['motif']}")
    # Bout en bout dans le papier : ouverture 99 sous la limite 100, remplie à l'ouverture, objectif 104 compté
    plan = {"id": "X", "cree_utc": "2024-01-01T00:00", "source": "test", "sens": "long", "declencheur": "limite",
            "entree": "100", "stop": "97", "obj1": "", "obj2": "104", "expire_utc": "2024-01-02T00:00",
            "risque_eur": "2.5"}
    r = papier.evaluer(plan, bougies([(99, 105, 98.5, 103), plat]))
    verifier("papier : limite remplie à l'ouverture, objectif dans la bougie d'entrée", r["etat"] == "clos"
             and r["motif"] == "objectif" and proche(r["prix_entree"], 99.0), f"{r['etat']} {r['motif']}")
    r = papier.evaluer(plan, bougies([(96, 98, 95, 97), plat]))
    verifier("papier : ouverture déjà au-delà du stop, plan annulé", r["etat"].startswith("annulé : stop déjà dépassé"))

    # 2. Financement : un jour incomplet est inconnu, jamais complété
    df = pd.DataFrame({"date": ["2024-01-01", "2024-01-02", "2024-01-03"], "cumul_jour_pct": [0.03, 0.02, float("nan")],
                       "releves": [24, 23, 24]})
    f = sim.financement_journalier(df)
    verifier("financement : jour à 23 relevés exclu, jour vide exclu", f == {"2024-01-01": 0.0003}, str(f))
    verifier("financement : sans colonne de relevés, tout est gardé",
             sim.financement_journalier(df.drop(columns="releves").iloc[:2]) == {"2024-01-01": 0.0003, "2024-01-02": 0.0002})
    fk = outils.lire("financement_kraken.csv")
    fd = outils.lire("financement_deribit.csv")
    jour = fk["date"].iloc[-5]
    J0, _ = backtest.charger()
    avant_d = float(J0.loc[J0["date"] == jour, "fin_deribit"].iloc[0])
    try:
        fk2 = fk.copy()
        fk2.loc[fk2["date"] == jour, "releves"] = 23
        fk2.to_csv(outils.chemin("financement_kraken.csv"), index=False)
        J1, _ = backtest.charger()
        ligne = J1[J1["date"] == jour].iloc[0]
        verifier("backtest : jour Kraken incomplet inconnu, Deribit complet pris à la place",
                 ligne["fin_kraken"] != ligne["fin_kraken"] and proche(ligne["fin_jour"], avant_d / 100),
                 f"{ligne['fin_kraken']} {ligne['fin_jour']}")
        fd2 = fd.copy()
        fd2.loc[fd2["date"] == jour, "releves"] = 23
        fd2.to_csv(outils.chemin("financement_deribit.csv"), index=False)
        J2, _ = backtest.charger()
        x = J2.loc[J2["date"] == jour, "fin_jour"].iloc[0]
        verifier("backtest : deux sources incomplètes, financement du jour inconnu", x != x, str(x))
    finally:
        fk.to_csv(outils.chemin("financement_kraken.csv"), index=False)
        fd.to_csv(outils.chemin("financement_deribit.csv"), index=False)

    # 3. Durée sous un sommet : le temps passé au sommet ne compte pas ; départ à la première entrée
    import risque
    jours = risque.plus_longue_baisse_jours(np.array([1.01, 1.0201]), ["2024-01-01", "2024-06-01"], "2023-12-30")
    verifier("risque : deux gains espacés, aucune baisse", proche(jours, 0.0), f"{jours}")
    jours = risque.plus_longue_baisse_jours(np.array([0.99, 1.02]), ["2024-01-10", "2024-03-01"], "2024-01-01")
    verifier("risque : perte au premier trade, comptée depuis la première entrée", proche(jours, 60.0), f"{jours}")
    jours = risque.plus_longue_baisse_jours(np.array([1.05, 1.0, 0.98]), ["2024-01-01", "2024-02-01", "2024-03-01"],
                                            "2023-12-01")
    verifier("risque : baisse jamais rattrapée, comptée jusqu'à la fin", proche(jours, 60.0), f"{jours}")


def test_audit_conventions():
    """Changements de conventions de l'audit du moteur (30 nov. 2026)."""
    plat = (100, 101, 99, 100)
    # 1. Financement : bougie tenue en partie, payé s'il coûte, jamais reçu
    for jour, attendu, nom in ((-0.0012, -0.0004, "reçu : bougie du stop non créditée"),
                               (0.0012, 0.0006, "payé : bougie du stop comptée")):
        t = sim.simuler(bougies([plat, plat, (100, 100, 95, 96)], fin=jour), 0, 1, 96.5, None, 120, 2)
        verifier(f"financement {nom}", t["motif"] == "stop" and proche(t["fin"], attendu, 1e-12), f"{t['fin']}")
    t = sim.simuler(bougies([plat, (100, 105, 99, 104), (104, 105, 103, 104)], fin=-0.0012), 0, 1, 96, 104.8, 120, 2)
    verifier("financement reçu : la moitié sortie à l'objectif 1 n'est pas créditée dans sa bougie",
             t["motif"] == "objectif 1 puis durée" and proche(t["fin"], -0.0002 * 2.0, 1e-12), f"{t['fin']}")
    t = sim.simuler(bougies([(102, 103, 99.5, 101), plat], fin=-0.0012), 0, 1, 97, None, 120, 1, entree=100.0)
    verifier("financement reçu : bougie d'une entrée en cours de bougie non créditée", proche(t["fin"], -0.0002, 1e-12),
             f"{t['fin']}")
    t = sim.simuler(bougies([(102, 103, 99.5, 101), plat], fin=0.0012), 0, 1, 97, None, 120, 1, entree=100.0)
    verifier("financement payé : bougie d'une entrée en cours de bougie comptée", proche(t["fin"], 0.0004, 1e-12))
    t = sim.simuler(bougies([plat, (90, 91, 89, 90)], fin=-0.0012), 0, 1, 96, None, 120, 1)
    verifier("financement reçu : bougie d'une sortie à l'ouverture non créditée", t["motif"] == "stop"
             and proche(t["fin"], -0.0002, 1e-12))
    t = sim.simuler(bougies([plat] * 6, fin=-0.0012), 0, 1, 90, None, 120, 5)
    verifier("financement reçu : jour entier tenu jusqu'à la clôture, crédité en entier", proche(t["fin"], -0.0012, 1e-12))

    # 2. Taux horaires : prioritaires quand toutes les heures de la bougie sont connues
    df = pd.DataFrame({"date": ["2024-01-01 00:00", "2024-01-01 04:00", "2024-01-01 08:00"], "ouverture": [100.0] * 3,
                       "haut": [101.0] * 3, "bas": [99.0] * 3, "cloture": [100.0] * 3})
    heures = pd.date_range("2024-01-01 00:00", periods=8, freq="h")       # 0 h à 7 h : 4e heure de la 2e bougie absente
    fh = pd.Series(0.0001, index=heures).drop(pd.Timestamp("2024-01-01 07:00"))
    B = sim.barres(df, {"2024-01-01": 0.0012}, fin_horaire=fh)
    verifier("taux horaires : somme des heures, sinon part du jour", proche(B["fin"][0], 0.0004, 1e-12)
             and proche(B["fin"][1], 0.0002, 1e-12) and proche(B["fin"][2], 0.0002, 1e-12), str(B["fin"]))
    B = sim.barres(df, None, fin_horaire=fh)
    verifier("taux horaires : heure manquante sans total du jour, inconnu", proche(B["fin"][0], 0.0004, 1e-12)
             and np.isnan(B["fin"][1]) and np.isnan(B["fin"][2]))
    B = sim.barres(df.assign(date=["2024-01-01 00:00", "2024-01-01 01:00", "2024-01-01 02:00"]), None, pas_h=1,
                   fin_horaire=fh)
    verifier("taux horaires : bougies d'une heure", np.allclose(B["fin"], 0.0001))

    # 3. Simulations de risque : épisodes entiers, autant que dans le passé
    import risque
    groupes = [np.array([1.0]), np.array([2.0, 2.0]), np.array([3.0, 3.0, 3.0])]
    rng = np.random.default_rng(0)
    entiers = True
    for _ in range(200):
        x = risque.tirage_episodes(groupes, rng)
        runs = [(v, sum(1 for _ in g)) for v, g in __import__("itertools").groupby(x)]
        entiers &= all(n % int(v) == 0 for v, n in runs) and sum(n // int(v) for v, n in runs) == 3
    verifier("risque : chaque historique simulé = 3 épisodes entiers, aucun coupé", entiers)
    a = risque.simulations(np.array([1.0, -1.0, 0.5, -1.0]), np.array([0, 1, 2, 3]), 0.01, n=50)
    verifier("risque : épisodes d'un trade, nombre de trades constant", a["trades_p5"] == a["trades_p95"] == 4)
    a = risque.simulations(np.array([1.0, -1.0, 0.5]), np.array([0, 0, 1]), 0.01, n=200)
    verifier("risque : épisodes inégaux, nombre de trades variable", a["trades_p5"] < a["trades_p95"],
             f"{a['trades_p5']} {a['trades_p95']}")

    # 4. Kelly exact : maximum de E[log(1 + f·R)]
    verifier("Kelly exact : pari à 2 contre 1, une chance sur deux = 25 %", proche(risque.kelly_exact([2, -1]), 0.25, 1e-9)
             and proche(risque.kelly([2, -1]), 0.2))
    verifier("Kelly exact : espérance négative, 0", risque.kelly_exact([0.5, -1]) == 0.0)
    r = np.random.default_rng(3).choice([2.4, 1.2, -1.0, -1.0, 0.3], size=200)
    f = risque.kelly_exact(r)
    verifier("Kelly exact : dérivée nulle à l'optimum", abs(np.mean(r / (1 + f * r))) < 1e-9 and f > 0, f"{f:.4f}")
    tr = [{"R": x, "d": 0.02, "t_entree": f"2024-{1 + k // 28:02d}-{1 + k % 28:02d}",
           "t_sortie": f"2024-{1 + k // 28:02d}-{1 + k % 28:02d} 12:00"} for k, x in enumerate(r[:60])]
    L = "\n".join(risque.section({"X essai": tr}, n=50))
    verifier("risque : section avec Kelly exact et nombre de trades simulés", "maximum exact de E[log(1 + f·R)]" in L
             and "épisodes entiers par historique" in L, L[:400])


def test_validation_spa():
    """Reality Check et SPA (stats.tests_multiples) face à des cas connus et à une seconde implémentation (audit du
    30 nov. 2026, audit/validation_spa.py ; étude complète de taille et de puissance dans AUDIT.md)."""
    sys.path.insert(0, os.path.join(os.path.dirname(ICI), "audit"))
    import validation_spa as V
    n, k, S = 1000, 10, V.serie
    g = np.random.default_rng(0)
    perd = np.column_stack([S(n, g, -0.3, p_trade=.05) for _ in range(k)])
    fort = np.column_stack([S(n, g, 1.0, p_trade=.05)] + [S(n, g, p_trade=.05) for _ in range(k - 1)])
    foule = np.column_stack([S(n, g, 0.6, p_trade=.05)] + [S(n, g, -0.6, p_trade=.05) for _ in range(k - 1)])
    calme = np.column_stack([S(n, g, 0.25, p_trade=.05, echelle=.3)] + [S(n, g, p_trade=.05, echelle=4)
                                                                         for _ in range(k - 1)])
    a, b, c, d = (stats.tests_multiples(x, n_tirages=500) for x in (perd, fort, foule, calme))
    verifier("SPA : toutes perdantes, aucune conclusion", a["p_spa"] > 0.9 and a["p_rc"] > 0.9, f"{a['p_spa']} {a['p_rc']}")
    verifier("SPA : une règle nettement rentable détectée", b["p_spa"] < 0.01 and b["p_rc"] < 0.01 and b["meilleure"] == 0)
    verifier("SPA : une rentable parmi des perdantes, au moins aussi puissant que le Reality Check",
             c["p_spa"] <= c["p_rc"] and c["p_spa"] < 0.05, f"{c['p_spa']} {c['p_rc']}")
    verifier("SPA : rentable peu volatile parmi des nulles très volatiles, détectée par le SPA seul",
             d["p_spa"] < 0.05 and d["p_rc"] > 0.2, f"{d['p_spa']} {d['p_rc']}")
    for graine in (101, 104):
        gn = np.random.default_rng(graine)
        nul = np.column_stack([S(n, gn, p_trade=.05) for _ in range(k)])
        r, i = stats.tests_multiples(nul, n_tirages=1000), V.spa_independant(nul, 1000, graine=7)
        verifier(f"SPA : accord avec l'implémentation indépendante (jeu {graine})",
                 abs(r["p_spa"] - i["p_spa"]) < 0.06 and abs(r["p_rc"] - i["p_rc"]) < 0.06,
                 f"{r['p_spa']:.3f}/{i['p_spa']:.3f} {r['p_rc']:.3f}/{i['p_rc']:.3f}")
        x10 = nul.copy()
        x10[:, 2] *= 10
        e = stats.tests_multiples(x10, n_tirages=1000)
        verifier(f"SPA : studentisé, insensible à l'échelle d'une règle (jeu {graine})", abs(e["p_spa"] - r["p_spa"]) < 1e-9
                 and e["p_rc"] != r["p_rc"], f"{e['p_spa']} {r['p_spa']} / RC {e['p_rc']} {r['p_rc']}")


def test_provenance_prix():
    """Après une collecte, le fichier de prix garde la provenance de chaque ligne (ajouter_euros la conserve)."""
    p = outils.lire("btc_jour.csv")
    verifier("provenance : colonne source conservée dans le fichier de prix après la collecte",
             p is not None and "source" in p.columns and p["source"].notna().any(),
             "" if p is None else str(list(p.columns)))


def test_fusionner_tracabilite():
    os.environ["BTC_MAINTENANT"] = "2024-03-01T10:00"
    nom = "essai_trace.csv"
    for f in (nom, outils.REVISIONS, outils.PREMIERE_VUE):
        if os.path.exists(outils.chemin(f)):
            os.remove(outils.chemin(f))
    base = pd.DataFrame({"date": ["2024-01-01", "2024-01-02", "2024-01-03"], "cloture": [10.0, 11.0, 12.0]})
    outils.fusionner(nom, base, source="Coinbase")
    vue = pd.read_csv(outils.chemin(outils.PREMIERE_VUE))
    verifier("traçabilité : première collecte notée pour chaque nouvelle ligne",
             len(vue) == 3 and (vue["premiere_vue_utc"] == "2024-03-01T10:00:00Z").all())
    os.environ["BTC_MAINTENANT"] = "2024-03-02T10:00"
    t = outils.fusionner(nom, pd.DataFrame({"date": ["2024-01-02", "2024-01-03", "2024-01-04"],
                                             "cloture": [11.5, 12.0, 13.0]}), source="Kraken (secours)",
                         combler_seulement=True)
    verifier("traçabilité : le secours comble sans écraser", list(t["cloture"]) == [10.0, 11.0, 12.0, 13.0]
             and list(t["source"]) == ["Coinbase"] * 3 + ["Kraken (secours)"], str(list(t["source"])))
    t = outils.fusionner(nom, pd.DataFrame({"date": ["2024-01-02"], "cloture": [11.2]}), source="Coinbase")
    rev = pd.read_csv(outils.chemin(outils.REVISIONS), dtype=str)
    verifier("traçabilité : une valeur passée révisée est consignée", len(rev) == 1 and rev["colonne"].iat[0] == "cloture"
             and float(rev["ancien"].iat[0]) == 11.0 and float(rev["nouveau"].iat[0]) == 11.2, rev.to_string())
    outils.fusionner(nom, pd.DataFrame({"date": ["2024-01-04"], "cloture": [13.4]}), source="Kraken (secours)")
    verifier("traçabilité : la date la plus récente peut encore se former, sans révision consignée",
             len(pd.read_csv(outils.chemin(outils.REVISIONS))) == 1)
    vue = pd.read_csv(outils.chemin(outils.PREMIERE_VUE))
    verifier("traçabilité : une ligne déjà vue n'est pas renotée", len(vue) == 4)
    del os.environ["BTC_MAINTENANT"]
    for f in (nom, outils.REVISIONS, outils.PREMIERE_VUE):
        os.remove(outils.chemin(f))


if __name__ == "__main__":
    test_fusionner_tracabilite()
    test_risque()
    test_papier_cl_et_classement()
    test_regimes()
    test_tests_multiples()
    test_qualite()
    test_sensibilite_stop()
    test_largeur_stops()
    test_simulation()
    test_stats()
    test_papier()
    test_papier_v3()
    test_controle_short()
    test_scenarios_et_bougies()
    test_collecte()
    test_provenance_prix()
    rapport, pap = test_backtest()
    test_audit_bugs()
    test_audit_conventions()
    test_validation_spa()
    print()
    if ECHECS:
        print(f"{len(ECHECS)} ECHEC(S) : {ECHECS}")
        sys.exit(1)
    print("TOUS LES TESTS PASSENT")
    if "--rapport" in sys.argv:
        print("\n" + rapport + "\n" + pap)
        print(open(outils.chemin("dernier.md"), encoding="utf-8").read())
