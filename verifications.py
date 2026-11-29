# -*- coding: utf-8 -*-
"""
Contrôles de fuite d'information et de profondeur d'historique, sur les données réelles (29 nov. 2026).

Inspirés de deux outils de Freqtrade (lookahead-analysis et recursive-analysis), portés sur le moteur de btc-data :
ils ne peuvent pas être lancés tels quels ici, Freqtrade travaillant sur ses propres stratégies et données.

1. Fuite d'information (troncature) : on recharge l'historique coupé à plusieurs dates et on recalcule tout. Chaque
   valeur connue avant la coupure (indicateurs, biais, régime, ATR, signaux des règles journalières et des
   configurations 4 h, trades clos avant la coupure) doit être identique à celle du calcul complet. Une différence
   veut dire qu'un calcul lit une donnée postérieure.
2. Profondeur d'historique : on recharge l'historique en le faisant commencer plus tard. Après une période
   d'initialisation (fenêtre de l'indicateur), chaque valeur doit redevenir identique au calcul complet. Une valeur
   qui ne se stabilise jamais dépend de tout le passé (moyenne exponentielle, cumul...) : en direct, avec un
   historique différent, elle donnerait d'autres signaux.

Limites : ne vérifie que ce qui est calculé par backtest.charger, regles_jour et configurations_h4 ; un signal qui
ne se déclenche jamais sur la période n'est pas mis à l'épreuve. Un contrôle propre n'établit aucune rentabilité.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import backtest

INDICATEURS_J = ("mm50", "mm200", "mm200s", "sup20_prec", "res20_prec", "var7", "biais", "mvrv", "dxy", "fin_jour")
COUPURES_J = (700, 300, 60)           # jours avant la fin de l'historique
DEBUTS_ANS = (1, 2, 4)                # l'historique commence 1, 2 ou 4 ans plus tard


def calculer(J: pd.DataFrame, B: dict) -> dict[str, pd.Series]:
    """Toutes les valeurs à comparer, indexées par date (jour ou bougie de 4 h)."""
    out = {}
    jours = J["date"].astype(str).to_numpy()
    for col in INDICATEURS_J:
        if col in J.columns:
            out[f"J.{col}"] = pd.Series(J[col].to_numpy(float), index=jours)
    for reg in backtest.regles_jour(J):
        out[f"signal.{reg['id']}"] = pd.Series(reg["m"].fillna(False).astype(float).to_numpy(), index=jours)
    dates = np.asarray(B["date"]).astype(str)
    out["B.atr"] = pd.Series(B["atr"], index=dates)
    out["B.regime"] = pd.Series(B["regime"].astype(float), index=dates)
    for cf in backtest.configurations_h4(J, B):
        s = pd.Series(0.0, index=dates)
        for j, stop in cf.get("signaux", []):
            s.iloc[int(j)] = float(stop)
        out[f"signal.{cf['id']}"] = s
    return out


def trades_clos(J: pd.DataFrame, B: dict) -> dict[str, list[tuple]]:
    out = {cf["id"]: [(t["t_entree"], t["t_sortie"], round(t["R"], 9)) for t in cf["trades"]]
           for cf in backtest.configurations_h4(J, B)}
    for reg in backtest.regles_jour(J):
        tr = backtest.trades_jour(J, B, reg["m"].fillna(False), reg["sens"])
        out[reg["id"]] = [(t["t_entree"], t["t_sortie"], round(t["R"], 9)) for t in tr]
    return out


def _egal(a: pd.Series, b: pd.Series) -> np.ndarray:
    x, y = a.to_numpy(float), b.to_numpy(float)
    return np.isclose(x, y, rtol=1e-9, atol=1e-12) | (np.isnan(x) & np.isnan(y))


def controle_fuites(complet: dict, trades_complets: dict, J: pd.DataFrame) -> list[dict]:
    res = []
    for recul in COUPURES_J:
        if len(J) <= recul + 400:
            continue
        coupe = str(J["date"].iat[-recul])
        d = backtest.charger(jusqu_a=coupe)
        if d is None:
            continue
        tronque, tr_t = calculer(*d), trades_clos(*d)
        ecarts, n_val = {}, 0
        for nom, s in complet.items():
            t = tronque.get(nom)
            if t is None:
                continue
            idx = s.index[(s.index.str[:10] <= coupe) & s.index.isin(t.index)]
            if nom.startswith("signal.") and len(t) and " " in str(t.index[-1]):
                # Signal de 4 h placé sur la dernière bougie de l'historique coupé : il n'est émis que si la bougie
                # d'entrée suivante existe (entrée à son ouverture). Ce n'est pas une donnée postérieure lue par le
                # calcul, seulement l'absence de la bougie où l'on entrerait : cette bougie est hors comparaison
                # (cassure du 2 févr. 2026 sur les données de test, contrôle du 29 nov. 2026).
                idx = idx[idx < t.index[-1]]
            ok = _egal(s.loc[idx], t.loc[idx])
            n_val += len(idx)
            if (~ok).any():
                ecarts[nom] = int((~ok).sum())
        n_tr, ecarts_tr = 0, {}
        for nom, tr in trades_complets.items():
            a = [x for x in tr if str(x[1])[:10] < coupe]
            b = [x for x in tr_t.get(nom, []) if str(x[1])[:10] < coupe]
            n_tr += len(a)
            if a != b:
                ecarts_tr[nom] = abs(len(a) - len(b)) or sum(x != y for x, y in zip(a, b))
        res.append({"coupe": coupe, "valeurs": n_val, "ecarts": ecarts, "trades": n_tr, "ecarts_trades": ecarts_tr})
    return res


def controle_profondeur(complet: dict, J: pd.DataFrame) -> list[dict]:
    res = []
    d0 = pd.Timestamp(str(J["date"].iat[0]))
    for ans in DEBUTS_ANS:
        debut = (d0 + pd.DateOffset(years=ans)).strftime("%Y-%m-%d")
        if debut >= str(J["date"].iat[-400]):
            continue
        d = backtest.charger(depuis=debut)
        if d is None:
            continue
        court = calculer(*d)
        stab = {}
        for nom, s in complet.items():
            t = court.get(nom)
            if t is None:
                continue
            idx = s.index[s.index.isin(t.index)]
            if not len(idx):
                continue
            ok = _egal(s.loc[idx], t.loc[idx])
            if ok.all():
                stab[nom] = 0.0
                continue
            dernier_ecart = int(np.flatnonzero(~ok)[-1])
            if dernier_ecart == len(idx) - 1:
                stab[nom] = float("inf")                          # jamais stabilisé : dépend de tout le passé
            else:
                stab[nom] = (pd.Timestamp(idx[dernier_ecart + 1][:10]) - pd.Timestamp(debut)).days
        res.append({"debut": debut, "stabilisation_jours": stab})
    return res


def controle_parite(J: pd.DataFrame, B: dict) -> list[dict]:
    """Chaque trade du backtest des règles suivies en papier, rejoué par le moteur du mode papier (papier.evaluer)
    sur les mêmes bougies, avec le plan que le robot inscrirait : résultat, sortie et motif doivent être identiques.
    Équivalent, pour ce dépôt, de la comparaison backtest / simulation continue de Freqtrade. Ne couvre pas la
    différence de bougies (le papier rejoue le perpétuel Kraken en bougies d'une heure, le backtest Coinbase en 4 h)."""
    import papier

    def plan_de(t, extra):
        cree = pd.Timestamp(str(B["date"][t["i"]]))
        return {"id": "parite", "cree_utc": cree.strftime("%Y-%m-%dT%H:%M"), "sens": "long" if t["sens"] == 1 else "short",
                "declencheur": "immediat", "expire_utc": (cree + pd.Timedelta(hours=6)).strftime("%Y-%m-%dT%H:%M"),
                "risque_eur": "2.5", **extra}

    res = []
    regs = {r["id"]: r for r in backtest.regles_jour(J)}
    for ident in ("S4", "L7"):
        if ident not in regs:
            continue
        tr = backtest.trades_jour(J, B, regs[ident]["m"].fillna(False), regs[ident]["sens"])
        extra = {"stop_pct": backtest.STOP, "obj_pct": backtest.OBJECTIF, "duree_h": backtest.DUREE * 24}
        res.append(_comparer(ident, tr, lambda t: plan_de(t, extra), B, papier))
    for cf in backtest.configurations_h4(J, B):
        if cf["id"] != "C-L":
            continue
        stops = {int(j): float(st) for j, st in cf["signaux"]}

        def plan_cl(t):
            cree = pd.Timestamp(str(B["date"][t["i"]]))
            return plan_de(t, {"stop": stops[t["i"] - 1], "obj1_r": backtest.M1, "obj2_r": backtest.M2,
                               "d_min": 0.015, "d_max": 0.06,
                               "sortie_utc": (cree + pd.Timedelta(hours=backtest.BARRES_MAX * 4)).strftime("%Y-%m-%dT%H:%M")})
        res.append(_comparer("C-L", cf["trades"], plan_cl, B, papier))
    return res


def _comparer(ident, trades, plan, B, papier) -> dict:
    ecarts, exemples = 0, []
    for t in trades:
        r = papier.evaluer(plan(t), B)
        ok = (r["etat"] == "clos" and abs(float(r["R"]) - t["R"]) < 1e-9 and str(r["t_sortie"]) == str(t["t_sortie"])
              and r["motif"] == t["motif"])
        if not ok:
            ecarts += 1
            if len(exemples) < 3:
                exemples.append(f"{t['t_entree']} : backtest {t['R']:+.4f} R ({t['motif']}), papier "
                                f"{r.get('R', float('nan')):+.4f} R ({r['etat']}, {r.get('motif', '')})")
    return {"regle": ident, "trades": len(trades), "ecarts": ecarts, "exemples": exemples}


def tout_verifier() -> dict | None:
    d = backtest.charger()
    if d is None:
        return None
    J, B = d
    complet, tr = calculer(J, B), trades_clos(J, B)
    return {"fuites": controle_fuites(complet, tr, J), "profondeur": controle_profondeur(complet, J),
            "series": len(complet), "parite": controle_parite(J, B)}


def section(v: dict | None) -> list[str]:
    L = ["## Contrôles de fuite d'information et de profondeur d'historique"]
    if v is None:
        return L + ["Données insuffisantes.", ""]
    L.append("Inspirés de Freqtrade (lookahead-analysis, recursive-analysis), portés sur ce moteur. Fuite : "
             "l'historique est coupé à plusieurs dates et tout est recalculé ; chaque valeur connue avant la "
             "coupure (indicateurs, biais, régime, ATR, signaux, trades clos) doit être identique. Profondeur : "
             "l'historique commence plus tard ; chaque valeur doit redevenir identique après l'initialisation. "
             "Ce qui ne se déclenche jamais n'est pas éprouvé, et un contrôle propre n'établit aucune rentabilité.")
    L.append("")
    L.append("| Coupure | Valeurs comparées | Valeurs différentes | Trades clos comparés | Trades différents |")
    L.append("|---|---|---|---|---|")
    total = 0
    for x in v["fuites"]:
        e = sum(x["ecarts"].values()) + sum(x["ecarts_trades"].values())
        total += e
        det = "; ".join(f"{k} {n}" for k, n in list(x["ecarts"].items())[:4])
        det_t = "; ".join(f"{k} {n}" for k, n in list(x["ecarts_trades"].items())[:4])
        L.append(f"| {x['coupe']} | {x['valeurs']} | {sum(x['ecarts'].values())}{(' : ' + det) if det else ''} | "
                 f"{x['trades']} | {sum(x['ecarts_trades'].values())}{(' : ' + det_t) if det_t else ''} |")
    L.append("")
    L.append(f"- **{'Aucune fuite détectée' if total == 0 else f'{total} écart(s) : un calcul lit une donnée postérieure'}**"
             f" sur {v['series']} séries.")
    L.append("")
    if v.get("parite"):
        L.append("Parité backtest / papier : chaque trade du backtest des règles suivies en papier est rejoué par le "
                 "moteur du mode papier (`papier.evaluer`), sur les mêmes bougies, avec le plan que le robot inscrirait. "
                 "Ne couvre pas l'écart de bougies (papier : perpétuel Kraken en 1 h ; backtest : Coinbase en 4 h).")
        L.append("")
        L.append("| Règle | Trades rejoués | Différents | Exemples |")
        L.append("|---|---|---|---|")
        for x in v["parite"]:
            L.append(f"| {x['regle']} | {x['trades']} | {x['ecarts']} | {'; '.join(x['exemples'])} |")
        L.append("")
    if v["profondeur"]:
        noms = sorted({k for p in v["profondeur"] for k in p["stabilisation_jours"]})
        L.append("Initialisation, en jours après le début de l'historique, avant que la valeur ne soit identique au "
                 "calcul complet (« jamais » : dépend de tout le passé) :")
        L.append("")
        L.append("| Série | " + " | ".join(f"début {p['debut']}" for p in v["profondeur"]) + " |")
        L.append("|---|" + "---|" * len(v["profondeur"]))
        jamais = []
        for nom in noms:
            cases = []
            for p in v["profondeur"]:
                x = p["stabilisation_jours"].get(nom)
                if x == float("inf"):
                    jamais.append(nom)
                cases.append("n.d." if x is None else ("jamais" if x == float("inf") else f"{x:.0f}"))
            if any(c not in ("0", "n.d.") for c in cases):
                L.append(f"| {nom} | " + " | ".join(cases) + " |")
        L.append("")
        n0 = sum(all(p["stabilisation_jours"].get(nom) == 0 for p in v["profondeur"]) for nom in noms)
        L.append(f"- {n0} série(s) sur {len(noms)} identiques dès le premier jour (non listées). "
                 + (f"**À examiner : {', '.join(sorted(set(jamais)))} ne se stabilise(nt) jamais.**" if jamais else
                    "Toutes les autres se stabilisent après leur fenêtre : aucune ne dépend de tout le passé."))
        L.append("")
    return L
