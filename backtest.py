#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Backtest du Bitcoin, long et short (version 2).

Ce que ce fichier cherche à établir : une règle a-t-elle, oui ou non, un avantage
statistique après frais ? Il ne cherche pas à produire de beaux résultats.

Principes :
- règles et paramètres fixés à l'avance, aucun réglage optimisé sur l'historique ;
- signal connu à la clôture d'une bougie, entrée à l'ouverture de la suivante ;
- sorties suivies sur des bougies de 4 heures ; stop prioritaire en cas de doute ;
- frais et glissement déduits ; financement réel quand il existe, jamais inventé ;
- trades regroupés par épisodes de marché, intervalle de confiance par bootstrap de blocs ;
- comparaison à une référence (mêmes plans, entrées à dates régulières) ;
- deux moitiés d'historique et sélection année par année (pseudo hors échantillon : règles et paramètres conçus en
  2026 sur tout l'historique ; seul le papier est hors échantillon) ;
- un backtest ne « valide » jamais : au mieux il désigne un candidat à suivre en mode papier.

Lit data/, écrit rapport/backtest.md et rapport/trades.csv.
"""
from __future__ import annotations

import datetime as dt
import os
import sys

import numpy as np
import pandas as pd

from outils import RACINE, RAPPORT, lire, lire_h4, nb, pct
from simulation import (FRAIS, FRAIS_STRESS, GLISSEMENT, GLISSEMENT_STRESS, HEURES_JOUR, barres, plan_structure,
                        simuler)
from stats import (BLOC_MOYEN_J, MIN_EPISODES, MIN_TRADES, N_TIRAGES_SPA, episodes, ic_episodes, resume,
                   serie_journaliere, tests_multiples, tirages_blocs, verdict)

STOP, OBJECTIF, DUREE = 0.04, 0.065, 7      # plan type des règles journalières
M1, M2, BARRES_MAX = 1.2, 2.4, 30           # configurations 4 h : objectifs à 1,2 R et 2,4 R, 5 jours au plus
TOUCHE, MARGE_STOP, MARGE_CASSURE = 0.003, 0.005, 0.015
# Disponibilité des données journalières externes (28 nov. 2026). Une décision prise à la clôture du jour J (0 h UTC
# le lendemain) ne peut utiliser qu'une donnée déjà publiée à cette heure. Mesuré sur l'historique Git du dépôt (heure
# de première apparition de chaque ligne, du 16 au 28 nov. 2026) : Coin Metrics publie la valeur du jour J 0,6 à 10 h
# après sa fin (médiane 6,7 h) ; aucune valeur macro du jour J n'a été vue avant 0 h UTC. Hypothèse prudente : on
# utilise la valeur de la veille. Sans retard : Fear & Greed (la valeur datée J paraît à 0 h UTC le jour J),
# financement (cumulé heure par heure, complet à la clôture) et prix.
RETARD_JOURS = {"mvrv": 1, "plateformes": 1, "dxy": 1, "taux10": 1, "ndx": 1, "vix": 1}
# Sensibilité à la largeur du stop (28 nov. 2026) : grille fixée à l'avance, lue comme un test de robustesse
ATR_N = 14
LARGEURS_ATR = (0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0)
# Régimes de marché (28 nov. 2026), définis à l'avance et connus à la clôture de la bougie du signal :
# tendance = dernière clôture journalière au-dessus ou au-dessous de la moyenne 200 jours (veille) ;
# volatilité = ATR(14) des bougies de 4 h rapporté au prix, au-dessus (« agité ») ou au-dessous (« calme ») de sa
# médiane des 180 jours précédents. Pas d'optimisation : seuils naturels (moyenne 200 jours, médiane).
VOL_FENETRE = 1080                     # 180 jours de bougies de 4 h
REGIMES = ("haussier calme", "haussier agité", "baissier calme", "baissier agité")


# ------------------------------------------------------------------- données
def charger(depuis: str | None = None, jusqu_a: str | None = None):
    """Prix, bougies et données externes, prêts pour le backtest.

    depuis / jusqu_a (dates AAAA-MM-JJ incluses) : ne lire qu'une partie de l'historique, pour les contrôles de fuite
    d'information (un historique coupé ne doit changer aucun signal passé) et de profondeur d'historique."""
    def garder(df):
        if df is None:
            return None
        j = df["date"].astype(str).str[:10]
        m = pd.Series(True, index=df.index)
        if depuis:
            m &= j >= depuis
        if jusqu_a:
            m &= j <= jusqu_a
        df = df[m].reset_index(drop=True)
        return df if len(df) else None

    def lire_c(nom):
        return garder(lire(nom))

    p, h4 = lire_c("btc_jour.csv"), garder(lire_h4())
    if p is None or len(p) < 400 or h4 is None or len(h4) < 2000:
        return None
    J = p.sort_values("date").reset_index(drop=True)

    def joindre(nom, colonnes):
        nonlocal J
        df = lire_c(nom)
        for c in colonnes.values():
            J[c] = np.nan
        if df is not None:
            ok = {k: v for k, v in colonnes.items() if k in df.columns}
            if ok:
                J = J.drop(columns=list(ok.values())).merge(df[["date", *ok]].rename(columns=ok), on="date", how="left")

    joindre("peur_avidite.csv", {"valeur": "peur"})
    joindre("financement_kraken.csv", {"cumul_jour_pct": "fin_kraken", "releves": "rel_kraken"})
    joindre("financement_deribit.csv", {"cumul_jour_pct": "fin_deribit", "releves": "rel_deribit"})
    # Jour incomplet (moins de 24 taux horaires) : son total est inconnu, jamais complété (audit du 30 nov. 2026 ;
    # avant, la somme des heures présentes sous-estimait le financement de 18 jours Deribit et 6 jours Kraken).
    for f_, n_ in (("fin_kraken", "rel_kraken"), ("fin_deribit", "rel_deribit")):
        J.loc[J[n_] < HEURES_JOUR, f_] = np.nan
    joindre("macro.csv", {"dxy": "dxy", "taux_10ans": "taux10", "nasdaq100": "ndx", "vix": "vix"})
    joindre("onchain.csv", {"mvrv": "mvrv", "btc_sur_plateformes": "plateformes"})
    J["fin_jour"] = (J["fin_kraken"].combine_first(J["fin_deribit"])) / 100.0   # part payée par les longs chaque jour
    jours_j = pd.to_datetime(J["date"])
    for col, retard in RETARD_JOURS.items():                                 # disponibilité réelle (voir RETARD_JOURS)
        s = pd.Series(J[col].to_numpy(float), index=jours_j)
        J[col] = s.shift(retard, freq="D").reindex(jours_j).to_numpy()
    for c in ("dxy", "taux10", "ndx", "vix"):
        J[c] = J[c].ffill(limit=5)                                           # week-ends et jours fériés

    c = J["cloture"]
    J["mm50"], J["mm200"] = c.rolling(50).mean(), c.rolling(200).mean()
    J["mm200s"] = c.rolling(1400).mean()                                     # 200 semaines
    J["var7"] = c / c.shift(7) - 1
    J["sur200"], J["sous200"] = c > J["mm200"], c < J["mm200"]
    J["sup20"], J["res20"] = J["bas"].rolling(20).min(), J["haut"].rolling(20).max()   # jusqu'au jour J inclus
    J["sup20_prec"], J["res20_prec"] = J["sup20"].shift(1), J["res20"].shift(1)        # jusqu'à la veille
    J["biais"] = biais_mecanique(J)

    H = h4.sort_values("date").reset_index(drop=True)
    fin = {d: v for d, v in zip(J["date"], J["fin_jour"]) if v == v}
    B = barres(H, fin)
    jours = pd.to_datetime(H["date"].str[:10])
    veille = (jours - pd.Timedelta(days=1)).dt.strftime("%Y-%m-%d")           # dernier jour terminé avant la bougie
    Jx = J.set_index("date")
    for col in ("sup20", "res20", "mm50", "mm200", "mm200s", "cloture"):
        B["j_" + col] = Jx[col].reindex(veille).to_numpy(float)
    B["sur200"] = B["j_cloture"] > B["j_mm200"]
    B["sous200"] = B["j_cloture"] < B["j_mm200"]
    B["week_end"] = pd.to_datetime(H["date"]).dt.dayofweek.to_numpy() >= 5
    B["atr"] = atr_barres(B)
    B["regime"] = regimes_barres(B)
    ouv = {d[:10]: k for k, d in enumerate(H["date"]) if d.endswith("00:00")}
    lendemain = (pd.to_datetime(J["date"]) + pd.Timedelta(days=1)).dt.strftime("%Y-%m-%d")
    J["i_entree"] = [ouv.get(d, -1) for d in lendemain]                       # bougie de 0 h du lendemain
    return J, B


FAMILLES = ["structure", "positionnement", "blockchain", "macro", "actifs"]


def biais_mecanique(J: pd.DataFrame) -> pd.Series:
    """Approximation mécanique du biais de la méthode, sur cinq des sept familles.

    Seuils conventionnels fixés à l'avance, non optimisés. Les familles « flux » (ETF) et
    « événements » n'ont pas d'historique exploitable : elles sont absentes de ce test.
    """
    f = familles_mecaniques(J)
    return f["structure"] + f["positionnement"] + f["blockchain"] + f["macro"] + f["actifs"]


def familles_mecaniques(J: pd.DataFrame) -> pd.DataFrame:
    """Note de chaque famille (de −2 à +2), jour par jour. NaN quand la donnée de la famille manque."""
    c = J["cloture"]
    f1 = np.sign(c - J["mm200"]) + np.sign(c - J["mm50"])                     # structure du prix
    fin3 = J["fin_jour"].rolling(3).mean()
    f2 = ((J["peur"] <= 20).astype(float) - (J["peur"] >= 80).astype(float)   # positionnement, à contre-pied
          + (fin3 < 0).astype(float) - (fin3 > 0.0009).astype(float)).clip(-2, 2)
    f2[J["peur"].isna()] = np.nan
    mv = J["mvrv"]
    f4 = pd.Series(0.0, index=J.index)
    f4[mv < 1] = 2
    f4[mv > 2.4] = -1
    f4[mv > 3] = -2
    ch = J["plateformes"].pct_change(30)
    f4 = (f4 + (ch < -0.01).astype(float) - (ch > 0.01).astype(float)).clip(-2, 2)   # sorties des plateformes = +
    f4[mv.isna()] = np.nan
    f5 = -np.sign(J["dxy"] - J["dxy"].rolling(50).mean()) - np.sign(J["taux10"] - J["taux10"].rolling(50).mean())
    f6 = (np.sign(J["ndx"] - J["ndx"].rolling(50).mean())
          + (J["vix"] < 15).astype(float) - (J["vix"] > 25).astype(float)).clip(-2, 2)
    f6[J["vix"].isna()] = np.nan
    # somme de −10 à +10, NaN si une famille manque
    return pd.DataFrame({"structure": f1, "positionnement": f2, "blockchain": f4, "macro": f5, "actifs": f6})


# ---------------------------------------------------------------- simulations
def _inacheve(t: dict, B: dict, i_max: int) -> bool:
    """Trade encore ouvert à la fin des données : on ne le compte pas."""
    return i_max > B["n"] - 1 and t["j"] == B["n"] - 1 and "durée" in t["motif"]


def trades_jour(J, B, masque, sens, stop=STOP, obj=OBJECTIF, jours=DUREE) -> list[dict]:
    """Règle journalière : signal à la clôture du jour, entrée à 0 h UTC, une position à la fois."""
    out, libre = [], -1
    for k in np.flatnonzero(np.asarray(masque, bool)):
        i = int(J["i_entree"].iat[k])
        if i < 0 or i <= libre:
            continue
        E = B["o"][i]
        i_max = i + jours * 6 - 1
        t = simuler(B, i, sens, E * (1 - sens * stop), None, E * (1 + sens * obj), i_max)
        if t is None:
            continue
        if _inacheve(t, B, i_max):
            break                     # position encore ouverte à la fin des données : aucune entrée après elle
        out.append(t)
        libre = t["j"]
    return out


def atr_barres(B: dict, n: int = ATR_N) -> np.ndarray:
    """ATR(n) en prix, calculé sur les bougies jusqu'à la bougie k incluse (connu à sa clôture)."""
    h, l, c = B["h"], B["l"], B["c"]
    pc = np.r_[np.nan, c[:-1]]
    tr = np.fmax(h - l, np.fmax(np.abs(h - pc), np.abs(l - pc)))
    return pd.Series(tr).rolling(n).mean().to_numpy()


def regimes_barres(B: dict) -> np.ndarray:
    """Code du régime de chaque bougie (indice dans REGIMES), -1 si inconnu. N'utilise que le passé de la bougie."""
    rel = B["atr"] / B["c"]
    med = pd.Series(rel).rolling(VOL_FENETRE, min_periods=VOL_FENETRE // 2).median().to_numpy()
    agite = rel > med
    code = np.full(B["n"], -1)
    connu = (med == med) & (rel == rel)
    for k, (tendance, vol) in enumerate(((B["sur200"], False), (B["sur200"], True), (B["sous200"], False),
                                         (B["sous200"], True))):
        code[connu & tendance & (agite == vol)] = k
    return code


def regime_actuel(B: dict) -> tuple[str, str]:
    """Régime de la dernière bougie de 4 h close : (date de début de la bougie, nom ou « indéterminé »)."""
    k = int(B["regime"][-1]) if B["n"] else -1
    return (str(B["date"][-1]) if B["n"] else ""), (REGIMES[k] if k >= 0 else "indéterminé")


def regime_trade(t: dict, B: dict) -> int:
    """Régime connu à la clôture de la bougie qui précède l'entrée (celle du signal)."""
    j = int(t["i"]) - 1
    return int(B["regime"][j]) if 0 <= j < B["n"] and "regime" in B else -1


def trades_h4(B, signaux, sens, k_atr: float | None = None) -> list[dict]:
    """Configuration 4 h : (bougie du signal, stop de structure) -> entrée à l'ouverture suivante.

    k_atr : à la place du stop de structure, stop à k_atr fois l'ATR de 4 h connu à la clôture du signal (sans
    bornes), objectifs toujours en R. Sert au test de sensibilité ; ne change pas les configurations."""
    out, libre = [], -1
    atr = B.get("atr")
    for j, stop in sorted(signaux):
        i = j + 1
        if i >= B["n"] or i <= libre or stop != stop:
            continue
        E = B["o"][i]
        a = atr[j] if atr is not None else np.nan
        if k_atr is None:
            ps = plan_structure(E, sens, stop)
            if ps is None:
                continue
            stop, d = ps
        else:
            if not a > 0:
                continue
            d = k_atr * a / E
            stop = E * (1 - sens * d)
        i_max = i + BARRES_MAX - 1
        t = simuler(B, i, sens, stop, E * (1 + sens * M1 * d), E * (1 + sens * M2 * d), i_max)
        if t is None:
            continue
        if _inacheve(t, B, i_max):
            break                     # position encore ouverte à la fin des données : aucune entrée après elle
        t["aligne"] = bool(B["sur200"][i] if sens == 1 else B["sous200"][i])
        t["week_end"] = bool(B["week_end"][i])
        t["k_atr"] = d * E / a if a > 0 else np.nan
        out.append(t)
        libre = t["j"]
    return out


_REF: dict = {}


def reference(B, sens, d, unique) -> float:
    """R moyen du même plan avec des entrées régulières (toutes les 20 heures), sans aucun signal."""
    cle = (sens, round(d, 3), unique)
    if cle not in _REF:
        r = []
        duree = DUREE * 6 if unique else BARRES_MAX
        for i in range(1200, B["n"] - duree, 5):
            E = B["o"][i]
            if unique:
                t = simuler(B, i, sens, E * (1 - sens * d), None, E * (1 + sens * d * OBJECTIF / STOP), i + duree - 1)
            else:
                t = simuler(B, i, sens, E * (1 - sens * d), E * (1 + sens * M1 * d), E * (1 + sens * M2 * d), i + duree - 1)
            if t:
                r.append(t["R"])
        _REF[cle] = float(np.mean(r)) if r else float("nan")
    return _REF[cle]


# ------------------------------------------------------------------ règles
def regles_jour(J) -> list[dict]:
    peur, var7, sous, sur = J["peur"], J["var7"], J["sous200"], J["sur200"]
    lundi = pd.to_datetime(J["date"]).dt.dayofweek == 6        # clôture du dimanche -> entrée le lundi à 0 h
    fin3 = J["fin_jour"].rolling(3).mean()
    b = J["biais"]
    return [
        {"id": "L0", "nom": "Référence : long chaque lundi", "sens": 1, "m": lundi},
        {"id": "L1", "nom": "Long en peur extrême (Fear & Greed ≤ 20)", "sens": 1, "m": peur <= 20},
        {"id": "L2", "nom": "Long en peur extrême, sous la moyenne 200 jours", "sens": 1, "m": (peur <= 20) & sous},
        {"id": "L3", "nom": "Long en peur extrême, au-dessus de la moyenne 200 jours", "sens": 1, "m": (peur <= 20) & sur},
        {"id": "L4", "nom": "Long après une purge (−10 % en 7 jours)", "sens": 1, "m": var7 <= -0.10},
        {"id": "L5", "nom": "Long après une purge, sous la moyenne 200 jours", "sens": 1, "m": (var7 <= -0.10) & sous},
        {"id": "L6", "nom": "Long quand le financement est négatif (3 jours)", "sens": 1, "m": fin3 < 0},
        {"id": "L7", "nom": "Long quand le biais mécanique est ≥ +5", "sens": 1, "m": b >= 5},
        {"id": "S0", "nom": "Référence : short chaque lundi", "sens": -1, "m": lundi},
        {"id": "S1", "nom": "Short sur rebond (+8 % en 7 jours) sous la moyenne 200 jours", "sens": -1,
         "m": (var7 >= 0.08) & sous},
        {"id": "S2", "nom": "Short en avidité extrême (Fear & Greed ≥ 80)", "sens": -1, "m": peur >= 80},
        {"id": "S3", "nom": "Short chaque lundi sous la moyenne 200 jours", "sens": -1, "m": lundi & sous},
        {"id": "S4", "nom": "Short quand le biais mécanique est ≤ −5", "sens": -1, "m": b <= -5},
    ]


def configurations_h4(J, B) -> list[dict]:
    """Les configurations que la méthode recommande réellement, définies mécaniquement."""
    o, h, l, c = B["o"], B["h"], B["l"], B["c"]
    c_prec = np.r_[np.nan, c[:-1]]
    bas3 = pd.Series(l).rolling(3).min().to_numpy() * (1 - MARGE_STOP)
    haut3 = pd.Series(h).rolling(3).max().to_numpy() * (1 + MARGE_STOP)
    sup, res = B["j_sup20"], B["j_res20"]
    haussiere, baissiere = c > o, c < o
    out = []

    def ajouter(ident, nom, sens, masque, stops):
        sig = [(int(j), float(stops[j])) for j in np.flatnonzero(masque)]
        out.append({"id": ident, "nom": nom, "sens": sens, "trades": trades_h4(B, sig, sens), "signaux": sig})

    ajouter("A-L", "Long sur rejet d'un support (plus bas de 20 jours)", 1,
            (l <= sup * (1 + TOUCHE)) & (c > sup) & haussiere & (c_prec > sup), bas3)
    ajouter("A-S", "Short sur rejet d'une résistance (plus haut de 20 jours)", -1,
            (h >= res * (1 - TOUCHE)) & (c < res) & baissiere & (c_prec < res), haut3)
    for cle, lib in (("mm50", "50 jours"), ("mm200", "200 jours"), ("mm200s", "200 semaines")):
        mm = B["j_" + cle]
        dessus, dessous = B["j_cloture"] > mm, B["j_cloture"] < mm
        ajouter(f"B-L-{cle}", f"Long sur rebond sur la moyenne {lib}", 1,
                dessus & (l <= mm * (1 + TOUCHE)) & (c > mm) & haussiere, bas3)
        ajouter(f"B-S-{cle}", f"Short sur rejet sous la moyenne {lib}", -1,
                dessous & (h >= mm * (1 - TOUCHE)) & (c < mm) & baissiere, haut3)

    # Cassures en clôture journalière, puis retour sur le niveau cassé (« rebond raté »)
    cj, ie = J["cloture"], J["i_entree"].to_numpy()
    for sens, niv, ident in ((-1, J["sup20_prec"], "S"), (1, J["res20_prec"], "L")):
        if sens == -1:
            casse = (cj < niv) & (cj.shift(1) >= niv.shift(1))
        else:
            casse = (cj > niv) & (cj.shift(1) <= niv.shift(1))
        evts = [(int(ie[k]), float(niv.iat[k])) for k in np.flatnonzero(casse.fillna(False).to_numpy()) if ie[k] > 0]
        sig = [(i - 1, L_ * (1 - sens * MARGE_CASSURE)) for i, L_ in evts]
        nom = ("Short sur cassure d'un support en clôture journalière" if sens == -1
               else "Long sur cassure d'une résistance en clôture journalière")
        out.append({"id": f"C-{ident}", "nom": nom, "sens": sens, "trades": trades_h4(B, sig, sens), "signaux": sig})
        retests = []
        for i, L_ in evts:
            for k in range(i, min(i + 42, B["n"])):
                if sens == -1 and h[k] >= L_ * (1 - TOUCHE) and c[k] < L_ and baissiere[k]:
                    retests.append((k, float(haut3[k])))
                    break
                if sens == 1 and l[k] <= L_ * (1 + TOUCHE) and c[k] > L_ and haussiere[k]:
                    retests.append((k, float(bas3[k])))
                    break
        nom = ("Short sur rebond raté (retour sous un support cassé)" if sens == -1
               else "Long sur retour au-dessus d'une résistance cassée")
        out.append({"id": f"D-{ident}", "nom": nom, "sens": sens, "trades": trades_h4(B, retests, sens),
                    "signaux": retests})
    return out


# -------------------------------------------------------- biais mécanique
def etude_biais(J) -> dict | None:
    c = J["cloture"]
    f7, f14 = (c.shift(-7) / c - 1), (c.shift(-14) / c - 1)
    ok = J["biais"].notna() & f7.notna()
    if ok.sum() < 500:
        return None
    b, x7, x14 = J["biais"][ok].to_numpy(), f7[ok].to_numpy(), f14[ok].to_numpy()
    classes = [("≤ −5 (baissier)", b <= -5), ("−4 à −2", (b >= -4) & (b <= -2)), ("−1 à +1 (neutre)", np.abs(b) <= 1),
               ("+2 à +4", (b >= 2) & (b <= 4)), ("≥ +5 (haussier)", b >= 5)]

    def rang(v):
        return np.argsort(np.argsort(v)).astype(float)

    def spearman(u, v):
        return float(np.corrcoef(rang(u), rang(v))[0, 1])

    ecarts = {nom: [] for nom, _ in classes}
    rhos = []
    for idx in tirages_blocs(len(b), 30, 1000):
        bb, xx = b[idx], x7[idx]
        tout = xx.mean()
        for (nom, _), m in zip(classes, [bb <= -5, (bb >= -4) & (bb <= -2), np.abs(bb) <= 1,
                                         (bb >= 2) & (bb <= 4), bb >= 5]):
            if m.sum() >= 5:
                ecarts[nom].append(xx[m].mean() - tout)
        rhos.append(spearman(bb, xx))
    lignes = []
    for nom, m in classes:
        if m.sum() == 0:
            lignes.append({"classe": nom, "jours": 0})
            continue
        e = ecarts[nom]
        idx = np.flatnonzero(m)
        lo, hi = (np.percentile(e, [2.5, 97.5]) if len(e) > 100 else (np.nan, np.nan))
        lignes.append({"classe": nom, "jours": int(m.sum()), "episodes": int(1 + (np.diff(idx) > 7).sum()),
                       "moy7": float(x7[m].mean()), "med7": float(np.median(x7[m])), "pos7": float((x7[m] > 0).mean()),
                       "moy14": float(np.nanmean(x14[m])), "ecart": float(x7[m].mean() - x7.mean()),
                       "lo": float(lo), "hi": float(hi)})
    lo, hi = np.percentile(rhos, [2.5, 97.5])
    return {"lignes": lignes, "rho": spearman(b, x7), "rho_lo": float(lo), "rho_hi": float(hi),
            "jours": int(len(b)), "debut": J["date"][ok].iloc[0], "fin": J["date"][ok].iloc[-1],
            "moy7": float(x7.mean())}


# ------------------------------------------------------------ walk-forward
def walk_forward(candidats: dict[str, list[dict]]) -> dict:
    """Chaque 1er janvier : on retient la règle la plus rentable sur le passé (au moins 30 trades,
    R moyen positif) et on la suit pendant l'année. Seuls les trades de l'année suivie comptent."""
    annees = sorted({t["t_entree"][:4] for tr in candidats.values() for t in tr})
    lignes, hors = [], []
    for an in annees[3:]:
        meilleur, score = None, 0.0
        for nom, tr in candidats.items():
            passe = [t["R"] for t in tr if t["t_sortie"][:4] < an]
            if len(passe) >= MIN_TRADES and np.mean(passe) > score:
                meilleur, score = nom, float(np.mean(passe))
        if meilleur is None:
            lignes.append({"an": an, "regle": "aucune règle rentable sur le passé", "passe": float("nan"), "n": 0,
                           "r": float("nan")})
            continue
        suivis = [t for t in candidats[meilleur] if t["t_entree"][:4] == an]
        hors += suivis
        lignes.append({"an": an, "regle": meilleur, "passe": score, "n": len(suivis),
                       "r": float(np.mean([t["R"] for t in suivis])) if suivis else float("nan")})
    hors = sorted(hors, key=lambda t: t["t_entree"])
    return {"lignes": lignes, "bilan": resume(hors) if hors else {"n": 0}}


# ---------------------------------------------------------- suivi de tendance
def tendance(J, sens, avec_fin) -> dict | None:
    d = J[J["mm200"].notna()]
    if avec_fin:
        d = d[d["fin_jour"].notna()]
    if len(d) < 365:
        return None
    d = d.reset_index(drop=True)
    c = d["cloture"]
    pos = (d["sur200"] if sens == 1 else d["sous200"]).shift(1, fill_value=False).astype(float)
    r = c.pct_change().fillna(0.0)
    chg = pos.diff().abs().fillna(pos.iloc[0])
    net = sens * pos * r - chg * (FRAIS + GLISSEMENT / 2)
    if avec_fin:
        net = net - sens * pos * d["fin_jour"]
    courbe = (1 + net).cumprod()
    ans = len(d) / 365.25
    return {"rendement": float(courbe.iloc[-1] ** (1 / ans) - 1), "creux": float((courbe / courbe.cummax() - 1).min()),
            "temps": float(pos.mean()), "detenir": float((c.iloc[-1] / c.iloc[0]) ** (1 / ans) - 1),
            "debut": d["date"].iloc[0], "fin": d["date"].iloc[-1]}


# -------------------------------------------------------------------- rapport
def r_(x, d=2):
    return "n.d." if x != x else f"{x:+.{d}f}".replace(".", ",") + " R"


def p_(x, d=1):
    return "n.d." if x != x else pct(x, d)


ENTETE = ("| Règle | Trades | Épisodes | Gagnants | R moyen | Intervalle à 95 % | Référence | "
          "Avec financement réel | 1re moitié | 2e moitié | Coûts dégradés | Verdict |")
SEP = "|---|---|---|---|---|---|---|---|---|---|---|---|"


def ligne(nom, s, ref) -> str:
    if s.get("n", 0) == 0:
        return f"| {nom} | 0 | | | | | | | | | | aucun trade |"
    fin = "n.d." if s["n_fin"] == 0 else f"{r_(s['r_fin'])} sur {s['n_fin']} (contre {r_(s['r_sans_fin_meme_periode'])} sans)"
    return (f"| {nom} | {s['n']} | {s['episodes']} | {nb(s['gagnants'] * 100)} % | {r_(s['r'])} | "
            f"{r_(s['lo'])} à {r_(s['hi'])} | {r_(ref)} | {fin} | {r_(s.get('r1', float('nan')))} | "
            f"{r_(s.get('r2', float('nan')))} | {r_(s['r_stress'])} | {verdict(s, ref)} |")


def sensibilite_stop(confs: list[dict], B: dict, univers: dict | None = None,
                     plateaux_out: list | None = None) -> list[str]:
    """Même signal, stop à k fois l'ATR de 4 h (grille LARGEURS_ATR), objectifs en R. Un avantage réel doit tenir sur
    plusieurs largeurs voisines (un plateau), pas sur une seule : on ne choisit pas la meilleure case."""
    L = ["## Sensibilité à la largeur du stop (configurations 4 heures)",
         f"Mêmes signaux et mêmes objectifs en R ({nb(M1, 1)} R et {nb(M2, 1)} R) ; seul le stop change : k fois l'ATR des "
         f"bougies de 4 heures ({ATR_N} bougies) connu à la clôture du signal, sans bornes. « Actuel » : stop de "
         "structure, avec sa largeur médiane en ATR. Chaque case : R moyen (trades) ; en dessous, avec coûts dégradés. "
         "Plateau : au moins 3 largeurs voisines encore positives avec coûts dégradés.",
         "",
         "| Configuration | Actuel | " + " | ".join(f"{nb(k, 2)} ATR" for k in LARGEURS_ATR) + " | Plateau |",
         "|---|---|" + "---|" * len(LARGEURS_ATR) + "---|"]

    def case(tr):
        if not tr:
            return "aucun trade"
        return (f"{r_(np.mean([t['R'] for t in tr]))} ({len(tr)})<br>"
                f"{r_(np.mean([t['R_stress'] for t in tr]))}")

    plateaux, n_cases = [], 0
    for cf in confs:
        base = cf["trades"]
        ks = [t["k_atr"] for t in base if t.get("k_atr") == t.get("k_atr")]
        actuel = case(base) + (f"<br>médiane {nb(float(np.median(ks)), 2)} ATR" if ks else "")
        cases, positifs = [], []
        for k in LARGEURS_ATR:
            tr = trades_h4(B, cf.get("signaux", []), cf["sens"], k_atr=k)
            if univers is not None:
                univers[f"{cf['id']} {cf['nom']}, stop à {nb(k, 2)} ATR"] = tr
            cases.append(case(tr))
            positifs.append(len(tr) >= MIN_TRADES and np.mean([t["R_stress"] for t in tr]) > 0)
            n_cases += 1
        suite = max((len(x) for x in "".join("1" if p else "0" for p in positifs).split("0")), default=0)
        plateau = suite >= 3
        if plateau:
            plateaux.append(cf["id"])
            if plateaux_out is not None:
                plateaux_out.append(cf["id"])
        L.append(f"| {cf['id']} {cf['nom']} | {actuel} | " + " | ".join(cases) + f" | {'oui' if plateau else 'non'} |")
    L.append("")
    L.append(f"- Configurations avec un plateau : {', '.join(plateaux) if plateaux else 'aucune'}. "
             f"Une case ne compte qu'avec au moins {MIN_TRADES} trades.")
    L.append(f"- {n_cases} cases testées : quelques cases positives par hasard sont attendues. Une case isolée ne prouve "
             "rien, et retenir la meilleure largeur serait de l'optimisation sur le passé. Un plateau désigne au mieux "
             "un candidat à confirmer en mode papier.")
    L.append("")
    return L


def test_global(univers: dict[str, list[dict]], B: dict) -> dict:
    """Reality Check et SPA sur toutes les règles testées, en R normal puis avec coûts dégradés."""
    jours = pd.date_range(B["date"][0][:10], B["date"][-1][:10], freq="D")
    noms = [n for n, tr in univers.items() if tr]
    out = {"noms": len(univers)}
    for cle in ("R", "R_stress"):
        X = np.column_stack([serie_journaliere(univers[n], jours, cle) for n in noms]) if noms else np.zeros((0, 0))
        r = tests_multiples(X) if noms else {"regles": 0}
        if r.get("regles"):
            r["nom"] = noms[r["meilleure"]]
            tr = univers[r["nom"]]
            r["n_trades"], r["r_trade"] = len(tr), float(np.mean([t[cle] for t in tr]))
        out[cle] = r
    return out


# Classement des stratégies (28 nov. 2026). Seuils fixés à l'avance, prudents :
# - abandonnée : intervalle à 95 % du backtest entièrement négatif ;
# - dégradée : suivie en papier, au moins 30 trades clos comptés et intervalle à 95 % entièrement négatif ;
# - validée hors échantillon : suivie en papier, critère préinscrit de JOURNAL.md rempli (au moins 30 trades papier
#   clos comptés, au moins 10 épisodes, intervalle à 95 % entièrement positif). Seul le papier est hors échantillon ;
# - significative au backtest : « candidat » au backtest ET meilleure au test global avec SPA p < 0,05. Dans
#   l'échantillon : à confirmer en papier (audit du 30 nov. 2026 ; avant, ce cas était appelé à tort « validée hors
#   échantillon ») ;
# - en papier : suivie en papier (règle inscrite d'office ou plans de Claude de cette configuration) ;
# - prometteuse : « candidat » ou « positif mais fragile » au backtest, ou plateau de sensibilité au stop ;
# - exploratoire : tout le reste (pas d'avantage démontré, ou échantillon insuffisant).
SUIVIES_PAPIER = {"S4": ("regle", "S4-"), "L7": ("regle", "L7-"), "C-L": ("regle", "CL-"), "D-S": ("claude", "D-S")}
MIN_PAPIER = 30


def resultats_papier() -> dict[str, dict]:
    """Résultats papier clos et comptés, par code de stratégie suivie (lit papier/resultats.csv s'il existe)."""
    dossier = os.path.dirname(os.environ.get("BTC_PLANS", os.path.join(RACINE, "papier", "plans.csv")))
    chemin_ = os.path.join(dossier, "resultats.csv")
    out = {}
    if not os.path.exists(chemin_):
        return out
    R = pd.read_csv(chemin_, dtype=str).fillna("")
    for code, (registre, cle) in SUIVIES_PAPIER.items():
        if registre == "regle":
            x = R[(R["registre"] == "regle") & R["id"].str.startswith(cle)]
            clos = x[x["etat"] == "clos"]
        else:
            x = R[(R["registre"] == "claude") & (R.get("configuration", "") == cle)]
            clos = x[(x["etat"] == "clos") & (x["compte"] == "oui")]
        r = pd.to_numeric(clos["R"], errors="coerce").dropna().to_numpy()
        d = {"n": len(r), "r": float(r.mean()) if len(r) else float("nan"), "lo": float("nan"), "hi": float("nan"),
             "episodes": 0, "ouverts": int((x["etat"] == "ouvert").sum())}
        if len(r) >= 5:
            ep = episodes(clos["t_entree"][pd.to_numeric(clos["R"], errors="coerce").notna()])
            d["lo"], d["hi"] = ic_episodes(r, ep)
            d["episodes"] = int(ep.max()) + 1
        out[code] = d
    return out


def classer(verdicts: list, plateaux: list[str], tg_tout: dict, papier_: dict[str, dict]) -> list[str]:
    """Section « Classement des stratégies »."""
    meilleure = tg_tout.get("R", {}).get("nom", "")
    p_spa = tg_tout.get("R", {}).get("p_spa", 1.0)
    L = ["## Classement des stratégies",
         "Statuts, du plus sévère au plus favorable : abandonnée (intervalle du backtest entièrement négatif), dégradée "
         f"(en papier, au moins {MIN_PAPIER} trades clos et intervalle entièrement négatif), exploratoire, prometteuse "
         "(candidat ou positif mais fragile au backtest, ou plateau de sensibilité au stop), en papier, significative "
         "au backtest (candidat et meilleure au test global avec SPA p < 0,05 : encore dans l'échantillon), validée "
         f"hors échantillon (en papier : au moins {MIN_PAPIER} trades clos, {MIN_EPISODES} épisodes et intervalle "
         "entièrement positif, critère de `JOURNAL.md`). Seuils fixés à l'avance.",
         "", "| Stratégie | Verdict du backtest | Plateau | Papier (clos comptés) | Statut |", "|---|---|---|---|---|"]
    compte = {}
    for nom, v, s in verdicts:
        code = nom.split()[0]
        pp = papier_.get(code) if code in SUIVIES_PAPIER else None
        plateau = code in plateaux
        if v == "négatif":
            statut = "abandonnée"
        elif pp and pp["n"] >= MIN_PAPIER and pp.get("hi", float("nan")) < 0:
            statut = "dégradée"
        elif (pp and pp["n"] >= MIN_PAPIER and pp.get("episodes", 0) >= MIN_EPISODES
              and pp.get("lo", float("nan")) > 0):
            statut = "validée hors échantillon"
        elif v.startswith("candidat") and p_spa < 0.05 and meilleure.startswith(code + " "):
            statut = "significative au backtest"
        elif pp is not None:
            statut = "en papier"
        elif v.startswith("candidat") or v == "positif mais fragile" or plateau:
            statut = "prometteuse"
        else:
            statut = "exploratoire"
        compte[statut] = compte.get(statut, 0) + 1
        txt_p = "" if pp is None else (f"{pp['n']} clos, {r_(pp['r'])}, {pp['ouverts']} ouvert(s)" if pp["n"]
                                       else f"aucun clos, {pp['ouverts']} ouvert(s)")
        L.append(f"| {nom} | {v} | {'oui' if plateau else ''} | {txt_p} | {statut} |")
    L.append("")
    L.append("- " + " ; ".join(f"{k} : {v}" for k, v in sorted(compte.items())) + ".")
    L.append("- Périodes de conception (voir `JOURNAL.md`) : C-L a été retenue pour le papier le 28 nov. 2026 après "
             "inspection de tout l'historique, et S4 et L7 le 15 nov. 2026 : leur backtest est dans l'échantillon et ne "
             "les confirme pas. Seuls les trades papier postérieurs (C-L : depuis le 29 nov. 2026) peuvent le faire.")
    if not compte.get("validée hors échantillon"):
        L.append("- **Aucune stratégie validée hors échantillon.** Les stratégies « en papier » sont suivies pour "
                 "accumuler des trades, pas parce qu'elles ont fait leurs preuves.")
    L.append("")
    return L


def trades_reference_h4(B: dict, sens: int, d: float = 0.03) -> list[dict]:
    """Entrées régulières sans signal (toutes les 20 heures), plan des configurations 4 h : la référence par régime."""
    out = []
    for i in range(1200, B["n"] - BARRES_MAX, 5):
        E = B["o"][i]
        t = simuler(B, i, sens, E * (1 - sens * d), E * (1 + sens * M1 * d), E * (1 + sens * M2 * d), i + BARRES_MAX - 1)
        if t:
            out.append(t)
    return out


def section_regimes(base: dict[str, list[dict]], B: dict) -> list[str]:
    """R moyen de chaque règle selon le régime de marché au moment du signal."""
    codes = B["regime"][B["regime"] >= 0]
    part = [float(np.mean(codes == k)) if len(codes) else float("nan") for k in range(len(REGIMES))]
    L = ["## Résultats par régime de marché",
         "Régime connu à la clôture du signal : tendance (clôture de la veille au-dessus ou au-dessous de la moyenne "
         "200 jours) et volatilité (ATR de 4 h au-dessus ou au-dessous de sa médiane des 180 jours précédents). "
         "Définitions fixées à l'avance. Part du temps passé dans chaque régime : "
         + " ; ".join(f"{REGIMES[k]} {nb(part[k] * 100)} %" for k in range(len(REGIMES))) + ".",
         "",
         "Chaque case : R moyen par trade (trades). ✓ : au moins 30 trades et intervalle à 95 % (tirage par épisodes) "
         "entièrement positif. Comparer chaque case à la référence du même régime : en tendance haussière, un long "
         "gagne souvent sans aucun signal.",
         "",
         "| Règle | " + " | ".join(REGIMES) + " |",
         "|---|" + "---|" * len(REGIMES)]

    def case(tr):
        if not tr:
            return "aucun trade"
        r = np.array([t["R"] for t in tr], float)
        ok = ""
        if len(r) >= MIN_TRADES:
            lo, _ = ic_episodes(r, episodes([t["t_entree"] for t in tr]))
            ok = " ✓" if lo > 0 else ""
        return f"{r_(float(r.mean()))} ({len(r)}){ok}"

    for sens, lib in ((1, "Référence long"), (-1, "Référence short")):
        tr = trades_reference_h4(B, sens)
        L.append(f"| *{lib} (entrées toutes les 20 h, stop 3 %)* | "
                 + " | ".join(case([t for t in tr if regime_trade(t, B) == k]) for k in range(len(REGIMES))) + " |")
    n_ok = 0
    for nom, tr in base.items():
        cases = [case([t for t in tr if regime_trade(t, B) == k]) for k in range(len(REGIMES))]
        n_ok += sum(c.endswith("✓") for c in cases)
        L.append(f"| {nom} | " + " | ".join(cases) + " |")
    L.append("")
    L.append(f"- {n_ok} case(s) ✓ sur {len(base) * len(REGIMES)}. Avec autant de cases, quelques-unes sortent par hasard : "
             "le test global ci-dessous inclut chaque règle filtrée par régime, et c'est lui qui tranche.")
    L.append("- Un régime où une règle perd nettement est une condition où il vaut mieux ne pas la suivre.")
    L.append("")
    return L


def section_test_global(tg: dict, tg_tout: dict | None = None) -> list[str]:
    L = ["## Test global : la meilleure règle bat-elle le hasard des tests multiples ?"]
    r, rs = tg.get("R", {}), tg.get("R_stress", {})
    if not r.get("regles"):
        L += ["Pas assez de données pour le test global.", ""]
        return L
    L.append(f"Toutes les règles et configurations de ce rapport, grille de sensibilité du stop comprise : "
             f"{r['regles']} séries ayant au moins un trade, sur {r['jours']} jours. Chaque série = R des trades "
             "clos chaque jour, 0 sans trade ; la référence est « ne rien faire ». Tirages : bootstrap stationnaire, "
             f"blocs de {BLOC_MOYEN_J} jours en moyenne, {N_TIRAGES_SPA} tirages communs à toutes les règles.")
    L.append("")
    L.append("| Coûts | Meilleure règle (t de Student) | Ses trades | R moyen par trade | Reality Check de White | SPA de Hansen |")
    L.append("|---|---|---|---|---|---|")
    lignes = [("normaux", r), ("dégradés", rs)]
    if tg_tout:
        lignes += [(f"normaux, avec filtres de régime ({tg_tout['R'].get('regles', 0)} séries)", tg_tout.get("R", {})),
                   ("dégradés, avec filtres de régime", tg_tout.get("R_stress", {}))]
    for lib, x in lignes:
        if x.get("regles"):
            L.append(f"| {lib} | {x['nom']} ({nb(x['t_spa'], 2)}) | {x['n_trades']} | {r_(x['r_trade'])} | "
                     f"p = {nb(x['p_rc'], 3)} | p = {nb(x['p_spa'], 3)} |")
    L.append("")
    L.append("Lecture : p est la probabilité que le hasard seul, avec autant de règles, produise une meilleure règle "
             "au moins aussi bonne. Sous 0,05, la meilleure règle dépasse le hasard des tests multiples (ce n'est "
             "pas encore une validation : elle reste à confirmer en papier). Au-dessus, son résultat s'explique par "
             "le nombre de règles essayées. Le SPA, plus précis quand beaucoup de règles sont nettement perdantes, "
             "fait foi.")
    L.append("")
    return L


def rapport(J, B) -> tuple[str, pd.DataFrame]:
    t_milieu = B["date"][B["n"] // 2]
    tous, lignes_j, lignes_h, verdicts, candidats = [], [], [], [], {}
    univers: dict[str, list[dict]] = {}              # tout ce qui est testé, pour le test global

    def traiter(ident, nom, trades, sens, d_ref, unique, dest):
        s = resume(trades, t_milieu)
        ref = reference(B, sens, d_ref, unique)
        dest.append(ligne(f"{ident} {nom}", s, ref))
        univers[f"{ident} {nom}"] = trades
        if s.get("n", 0):
            verdicts.append((f"{ident} {nom}", verdict(s, ref), s))
            for t in trades:
                tous.append({**t, "regle": ident})
        return s

    for reg in regles_jour(J):
        tr = trades_jour(J, B, reg["m"].fillna(False), reg["sens"])
        traiter(reg["id"], reg["nom"], tr, reg["sens"], STOP, True, lignes_j)
        if reg["id"] not in ("L0", "S0"):
            candidats[f"{reg['id']} {reg['nom']}"] = tr

    confs = configurations_h4(J, B)
    for cf in confs:
        tr = cf["trades"]
        d_med = float(np.median([t["d"] for t in tr])) if tr else 0.03
        traiter(cf["id"], cf["nom"], tr, cf["sens"], d_med, False, lignes_h)
        al = [t for t in tr if t["aligne"]]
        if cf["id"][0] in "ACD":
            traiter(cf["id"] + "+", cf["nom"] + ", dans le sens de la moyenne 200 jours", al, cf["sens"], d_med, False,
                    lignes_h)
            candidats[f"{cf['id']}+ {cf['nom']}, dans le sens de la tendance"] = al
        candidats[f"{cf['id']} {cf['nom']}"] = tr

    wf = walk_forward(candidats)
    base = dict(univers)                             # règles et configurations, avant la grille de sensibilité
    plateaux: list[str] = []
    L_sens = sensibilite_stop(confs, B, univers, plateaux)
    tg = test_global(univers, B)
    par_regime = {f"{n} · {REGIMES[k]}": [t for t in tr if regime_trade(t, B) == k]
                  for n, tr in base.items() for k in range(len(REGIMES))}
    tg_tout = test_global({**univers, **par_regime}, B)   # tout ce qui a été regardé : c'est lui qui fait foi
    eb = etude_biais(J)
    testees = [v for v in verdicts if v[1] != "échantillon insuffisant"]
    cand = [v for v in verdicts if v[1].startswith("candidat")]
    fragiles = [v for v in verdicts if v[1] == "positif mais fragile"]
    negatifs = [v for v in verdicts if v[1] == "négatif"]

    L: list[str] = []
    L.append(f"# Backtest BTC, version 2 ({dt.datetime.now(dt.timezone.utc).strftime('%d/%m/%Y %H:%M')} UTC)")
    L.append("")
    L.append("## En bref")
    p_spa = tg_tout.get("R", {}).get("p_spa", 1.0)
    if p_spa >= 0.05:
        L.append("**AUCUNE STRATÉGIE N'A DÉMONTRÉ D'AVANTAGE EXPLOITABLE.** "
                 f"Test global sur {tg_tout['R'].get('regles', 0)} règles, filtres de régime compris : la meilleure ne "
                 f"bat pas le hasard des tests multiples (SPA de Hansen, p = {nb(p_spa, 2)}).")
    else:
        L.append(f"**La meilleure règle, {tg_tout['R']['nom']}, dépasse le hasard des tests multiples (SPA de Hansen, "
                 f"p = {nb(p_spa, 3)}).** Candidate à confirmer en mode papier, pas une stratégie validée.")
    L.append("")
    L.append(f"- {len(verdicts)} règles ou configurations testées, dont {len(testees)} avec assez de trades pour conclure "
             f"(au moins {MIN_TRADES} trades et {MIN_EPISODES} épisodes).")
    if cand:
        L.append(f"- **{len(cand)} candidat(s)** : " + " ; ".join(f"{n} ({r_(s['r'])} par trade)" for n, _, s in cand)
                 + ". Un candidat n'est pas validé : il doit se confirmer en mode papier.")
    else:
        L.append("- **Aucune configuration n'a d'avantage statistique démontré après frais.**")
    if fragiles:
        L.append(f"- {len(fragiles)} positive(s) mais fragile(s) (instable d'une moitié à l'autre, pas mieux que la "
                 "référence, ou effacée par des coûts dégradés) : " + " ; ".join(n for n, _, _ in fragiles) + ".")
    if negatifs:
        L.append(f"- {len(negatifs)} nettement perdante(s) : " + " ; ".join(n for n, _, _ in negatifs) + ".")
    attendus = len(testees) * 0.025
    L.append(f"- Avec {len(testees)} tests, le hasard seul ferait ressortir environ {nb(attendus, 1)} faux « positif ». "
             "Un résultat isolé ne prouve rien.")
    b = wf["bilan"]
    if b.get("n", 0):
        L.append(f"- Sélection annuelle sur le passé (règle choisie chaque 1er janvier, puis suivie ; pseudo hors "
                 f"échantillon, voir sa section) : {b['n']} trades, {r_(b['r'])} par trade, intervalle {r_(b['lo'])} "
                 f"à {r_(b['hi'])}.")
    if eb:
        sens = "aucun lien mesurable" if eb["rho_lo"] <= 0 <= eb["rho_hi"] else (
            "lien positif" if eb["rho"] > 0 else "lien inverse")
        L.append(f"- Biais mécanique (cinq familles sur sept) et variation du prix à 7 jours : {sens} "
                 f"(corrélation de rang {nb(eb['rho'], 2)}, intervalle {nb(eb['rho_lo'], 2)} à {nb(eb['rho_hi'], 2)}).")
    L.append("- Le biais complet de la méthode (avec les flux des ETF et les événements) ne peut pas être rejoué sur le "
             "passé : seul le mode papier (`rapport/papier.md`) peut le juger.")
    L.append("")

    L.append("## Comment lire")
    L.append(f"- Données : bougies de 4 heures du {B['date'][0][:10]} au {B['date'][-1][:10]} ({nb(B['n'])} bougies).")
    L.append(f"- 1 R = la perte prévue quand le stop saute, frais ({nb(FRAIS * 100, 2)} % par ordre) et glissement "
             f"({nb(GLISSEMENT * 100, 2)} % au stop) compris. −0,10 R par trade : on perd 10 % de la mise risquée à chaque trade.")
    L.append("- Épisodes : les trades séparés de moins de 10 jours comptent comme un seul épisode de marché "
             "(30 jours au plus par épisode). "
             "L'intervalle à 95 % est calculé en tirant au sort des épisodes entiers (bootstrap par blocs).")
    L.append("- Référence : le même plan, avec des entrées toutes les 20 heures sans aucun signal. "
             "Une règle doit faire mieux pour avoir un intérêt.")
    L.append("- Avec financement réel : résultat sur les seuls trades dont le financement est connu "
             "(Kraken depuis un an, Deribit depuis 2019), comparé au même échantillon sans financement. "
             "Aucun financement n'est supposé quand il manque.")
    L.append(f"- Moitiés : avant et après le {t_milieu[:10]}. Coûts dégradés : frais doublés, glissement triplé.")
    from simulation import GLISSEMENT_MARCHE, HYPOTHESES
    L.append(f"- Hypothèses d'exécution (`simulation.HYPOTHESES`, modifiables par variable d'environnement) : "
             f"glissement des ordres au marché sans stop (entrée à l'ouverture, sortie en fin de durée) "
             f"{nb(GLISSEMENT_MARCHE * 100, 2)} %{' (optimiste : spread non collecté)' if GLISSEMENT_MARCHE == 0 else ''} ; "
             f"ordre limite : {HYPOTHESES['ordre_limite']} ; stop et objectif dans la même bougie : "
             f"{HYPOTHESES['stop_et_objectif_meme_bougie']}.")
    L.append("- Données externes : chaque décision n'utilise que ce qui était publié à la clôture (0 h UTC). On-chain "
             "(Coin Metrics) et macro : valeur de la veille, leur publication arrivant après minuit (mesuré sur "
             "l'historique du dépôt). Fear & Greed, financement et prix : valeur du jour. Depuis cette correction "
             "(28 nov. 2026), S4 et L7 ne profitent plus d'une information que l'on n'aurait pas eue.")
    L.append("- Verdicts : « candidat » exige un intervalle entièrement positif, deux moitiés positives, "
             "mieux que la référence et un résultat encore positif avec des coûts dégradés.")
    L.append("")

    L.append("## Règles journalières")
    L.append(f"Stop {nb(STOP * 100)} %, objectif {nb(OBJECTIF * 100, 1)} %, {DUREE} jours au plus, sortie unique.")
    L.append("")
    L += [ENTETE, SEP, *lignes_j, ""]

    L.append("## Configurations de la méthode, en bougies de 4 heures")
    L.append(f"Entrée à l'ouverture de la bougie qui suit le signal. Stop derrière l'extrême des 3 dernières bougies "
             f"(entre 1,5 % et 6 % ; au-delà, pas de trade). Moitié de la position sortie à {nb(M1, 1)} R, stop ramené "
             f"à l'entrée, reste à {nb(M2, 1)} R, {BARRES_MAX // 6} jours au plus.")
    L.append("")
    L += [ENTETE, SEP, *lignes_h, ""]
    L.append("Définitions : support et résistance = plus bas et plus haut des 20 derniers jours ; « rejet » = la bougie "
             "touche le niveau (à 0,3 % près) puis clôture du bon côté ; « cassure » = clôture journalière au-delà du "
             "niveau ; « rebond raté » = dans les 7 jours après une cassure, retour au contact du niveau puis clôture "
             "du mauvais côté.")
    L.append("")
    L += L_sens
    L += section_regimes(base, B)
    L += section_test_global(tg, tg_tout)
    L += classer(verdicts, plateaux, tg_tout, resultats_papier())
    try:
        import risque
        suivies = {nom: tr for nom, tr in base.items() if nom.split()[0] in SUIVIES_PAPIER}
        L += risque.section(suivies)
    except Exception as e:  # noqa: BLE001 - la simulation du risque ne doit jamais bloquer le rapport
        L += ["## Gestion du risque : simulation en euros", f"Simulation impossible : {e}", ""]

    # Liquidité
    L.append("## Sensibilité à la liquidité (configurations 4 heures)")
    L.append("| Sens | Entrées en semaine | Entrées le week-end |")
    L.append("|---|---|---|")
    for sens, lib in ((1, "Long"), (-1, "Short")):
        tr = [t for cf in confs if cf["sens"] == sens for t in cf["trades"]]
        sem, we = [t["R"] for t in tr if not t["week_end"]], [t["R"] for t in tr if t["week_end"]]
        L.append(f"| {lib} | {r_(np.mean(sem)) if sem else 'n.d.'} sur {len(sem)} | "
                 f"{r_(np.mean(we)) if we else 'n.d.'} sur {len(we)} |")
    L.append("")

    if eb:
        L.append("## Le biais mécanique prédit-il la suite ?")
        L.append(f"Approximation du biais de la méthode sur cinq familles (structure, positionnement, blockchain, macro, "
                 f"actifs risqués), de −10 à +10, du {eb['debut']} au {eb['fin']}. Variation moyenne d'un jour "
                 f"quelconque à 7 jours : {p_(eb['moy7'])}.")
        L.append("")
        L.append("| Biais | Jours | Épisodes | Variation à 7 jours | Médiane | Hausse | À 14 jours | Écart à la moyenne | "
                 "Intervalle à 95 % de l'écart |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        for x in eb["lignes"]:
            if x["jours"] == 0:
                L.append(f"| {x['classe']} | 0 | | | | | | | |")
                continue
            L.append(f"| {x['classe']} | {x['jours']} | {x['episodes']} | {p_(x['moy7'])} | {p_(x['med7'])} | "
                     f"{nb(x['pos7'] * 100)} % | {p_(x['moy14'])} | {p_(x['ecart'])} | {p_(x['lo'])} à {p_(x['hi'])} |")
        L.append("")
        L.append("Si l'intervalle de l'écart contient zéro, la classe ne se distingue pas d'un jour quelconque. "
                 "Blocs de 30 jours pour le bootstrap.")
        L.append("")

    L.append("## Sélection annuelle sur le passé (pseudo hors échantillon)")
    L.append("Chaque 1er janvier, à partir de la 4e année, la règle au meilleur R moyen sur ses trades déjà clos (au "
             "moins 30, R moyen positif) est suivie pendant l'année. Ce test évite de choisir la règle en regardant "
             "l'année jugée. **Ce n'est pas une validation indépendante** : il ne corrige pas les biais suivants.")
    L.append("")
    L.append("| Biais | Corrigé ici ? | Ce qui le traite (en partie) |")
    L.append("|---|---|---|")
    L.append("| Choix des paramètres (stops, objectifs, durées, seuils du biais) | non : fixés en 2026 en voyant tout "
             "l'historique, jamais réestimés sur le passé | grille de sensibilité du stop ; papier |")
    L.append("| Conception des familles de règles | non : la liste des candidates a été imaginée en novembre 2026, avec "
             "la connaissance de 2017-2026 | papier seulement |")
    L.append("| Sélection de la meilleure règle chaque année | oui pour le choix entre candidates ; mais la procédure "
             "elle-même (critère, date, 3 ans de recul) a été choisie après coup, et ne fait que 7 choix | papier |")
    L.append("| Tests multiples sur les configurations | non | test global (SPA) : couvre les règles codées, la grille et "
             "les régimes, pas les idées écartées avant d'être codées ; sa p-valeur est donc plutôt trop favorable |")
    L.append("")
    L.append("| Année suivie | Règle retenue au 1er janvier | R moyen sur le passé | Trades de l'année | R moyen de l'année |")
    L.append("|---|---|---|---|---|")
    for x in wf["lignes"]:
        L.append(f"| {x['an']} | {x['regle']} | {r_(x['passe'])} | {x['n']} | {r_(x['r'])} |")
    L.append("")

    L.append("## Robustesse des règles journalières")
    L.append("R moyen quand on change le stop et la durée (objectif = 1,6 fois le stop). Nombre de trades entre parenthèses.")
    L.append("")
    par_id = {r["id"]: r for r in regles_jour(J)}
    for cle in ("L2", "S1"):
        reg = par_id[cle]
        L.append(f"**{reg['id']} {reg['nom']}**")
        L.append("")
        L.append("| Stop | 3 jours | 7 jours | 14 jours |")
        L.append("|---|---|---|---|")
        for st in (0.03, 0.04, 0.06):
            cases = []
            for du in (3, 7, 14):
                tr = trades_jour(J, B, reg["m"].fillna(False), reg["sens"], st, st * 1.625, du)
                cases.append("aucun trade" if not tr else f"{r_(np.mean([t['R'] for t in tr]))} ({len(tr)})")
            L.append(f"| {nb(st * 100)} % | " + " | ".join(cases) + " |")
        L.append("")

    L.append("## Suivi de tendance sans stop, sans levier")
    L.append("| Stratégie | Période | Rendement annuel | Pire baisse | Temps en position | Détenir sur la même période |")
    L.append("|---|---|---|---|---|---|")
    for sens, nom in ((1, "Long au-dessus de la moyenne 200 jours"), (-1, "Short sous la moyenne 200 jours")):
        for avec, lib in ((False, "sans financement"), (True, "avec financement réel")):
            t = tendance(J, sens, avec)
            if t:
                L.append(f"| {nom}, {lib} | {t['debut']} au {t['fin']} | {p_(t['rendement'])} | {p_(t['creux'])} | "
                         f"{nb(t['temps'] * 100)} % | {p_(t['detenir'])} |")
    L.append("")

    L.append("## Limites")
    L.append("- Les définitions mécaniques approchent les configurations de la méthode ; elles ne reproduisent pas le "
             "jugement d'une analyse (choix des niveaux, lecture des flux, actualité).")
    L.append("- Les flux des ETF, les liquidations et les événements ne sont pas testés, faute d'historique gratuit.")
    L.append("- Le financement réel avant 2025 est celui de Deribit, pas de Kraken.")
    L.append("- Dans une bougie de 4 heures, l'ordre entre stop et objectif reste inconnu : le stop est compté.")
    L.append("- L'historique couvre surtout des marchés haussiers : les règles « long » y sont flattées, les « short » pénalisées.")
    L.append("- Aucun réglage n'a été ajusté pour améliorer ces résultats.")
    L.append("")

    trades = pd.DataFrame(tous)
    if len(trades):
        trades["sens"] = np.where(trades["sens"] == 1, "long", "short")
        trades = trades[["regle", "sens", "t_entree", "t_sortie", "entree", "stop", "d", "motif", "R", "R_fin", "R_stress"]]
    return "\n".join(L), trades


def main() -> int:
    os.makedirs(RAPPORT, exist_ok=True)
    sortie = os.path.join(RAPPORT, "backtest.md")
    donnees = charger()
    if donnees is None:
        with open(sortie, "w", encoding="utf-8") as f:
            f.write("# Backtest BTC\n\nDonnées insuffisantes (prix journalier ou bougies de 4 heures manquants). "
                    "Relancer après une collecte réussie.\n")
        print("Backtest : données insuffisantes.")
        return 0
    texte, trades = rapport(*donnees)
    try:
        import verifications
        texte += "\n".join(verifications.section(verifications.tout_verifier())) + "\n"
    except Exception as e:  # noqa: BLE001 - les contrôles ne doivent jamais bloquer le rapport
        texte += f"\n## Contrôles de fuite d'information et de profondeur d'historique\nContrôles impossibles : {e}\n"
    try:                                             # manifeste de reproduction (code, versions, paramètres, données)
        import manifeste
        dossier_papier = os.path.dirname(os.environ.get("BTC_PLANS", os.path.join(RACINE, "papier", "plans.csv")))
        entrees = manifeste.fichiers_donnees(("btc_jour.csv", "h4/*.csv", "peur_avidite.csv", "financement_kraken.csv",
                                              "financement_deribit.csv", "macro.csv", "onchain.csv",
                                              os.path.join(dossier_papier, "resultats.csv")))
        m = manifeste.construire("backtest", manifeste.parametres_backtest(), entrees)
        titre, reste = texte.split("\n", 1)
        texte = f"{titre}\n\n{manifeste.ligne(m)}\n{reste}"
        m["empreinte_resultat"] = manifeste.empreinte_texte(texte)
        manifeste.ecrire(m)
    except Exception as e:  # noqa: BLE001 - le manifeste ne doit jamais bloquer le rapport
        print(f"Manifeste : échec ({e})")
    with open(sortie, "w", encoding="utf-8") as f:
        f.write(texte)
    trades.to_csv(os.path.join(RAPPORT, "trades.csv"), index=False, float_format="%.5g")
    print(f"Backtest : {len(trades)} trades simulés, rapport écrit dans {sortie}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
