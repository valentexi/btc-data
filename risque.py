# -*- coding: utf-8 -*-
"""
Gestion du risque : ce que donnerait chaque niveau de risque par trade, en euros (28 nov. 2026).

Risque fixe en fraction du capital (fixed fractional) : à chaque trade, on risque f du capital courant ; un trade de
R rapporte f × R du capital. Les R viennent du backtest, nets de frais et de glissement (financement compté seulement
quand il est connu, voir rapport/backtest.md). Les montants sont proportionnels : les variations du taux EUR/USD
pendant un trade de quelques jours sont négligées.

Pour chaque stratégie suivie en papier et chaque niveau de risque :
- historique : rendement total et annuel, pire baisse du capital, plus longue période sous un ancien sommet ;
- simulations : 2 000 historiques alternatifs, en tirant au sort, avec remise, autant d'épisodes de marché entiers que
  dans le passé (les trades d'un même épisode restent ensemble, aucun épisode n'est coupé ; le nombre de trades varie
  donc d'un historique à l'autre, comme dans stats.ic_episodes) ; capital final médian et défavorable (5e centile),
  probabilité d'une baisse de 20 % et d'une perte de la moitié du capital (« ruine ») ;
- taille de position : risque / distance au stop, en part du capital ; au-delà de 100 %, il faut du levier.
Kelly (part du capital à risquer qui maximise la croissance E[log(1 + f·R)]) : deux calculs (audit du 30 nov. 2026).
- approximation m / E[R²] : maximum du développement d'ordre 2 de E[log(1 + f·R)] ; négative quand m < 0 ;
- exact : maximum de E[log(1 + f·R)] sur f ≥ 0 (racine de E[R / (1 + f·R)] = 0), jamais négatif.
Calculés aussi sur la borne basse de l'intervalle de m (pour l'exact : R décalés pour que leur moyenne soit la borne
basse). Borne basse négative (approximation) ou nulle (exact) : aucun niveau de risque n'est démontré profitable.
Les deux supposent connue l'espérance, qui ne l'est pas : ils surestiment le bon niveau, même quand il est positif.

Aucun levier n'est recommandé parce qu'il améliorerait le passé. Rien ici ne passe d'ordre.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from stats import episodes, ic_episodes

NIVEAUX = (0.005, 0.01, 0.02, 0.05)        # risque par trade, en part du capital
CAPITAL_EUR = 500.0                        # dépôt Kraken (décision du 30 nov. 2026) : plafonds de perte par trade
                                           # 5 €, 10 € et 25 € selon la solidité de la lecture = 1 %, 2 % et 5 %
SEUIL_BAISSE, SEUIL_RUINE = 0.20, 0.50
N_SIM = 2000


def courbe(r: np.ndarray, f: float) -> np.ndarray:
    """Capital après chaque trade, pour 1 au départ. Un trade qui perdrait plus que le capital le ramène à 0."""
    return np.cumprod(np.maximum(1.0 + f * np.asarray(r, float), 0.0))


def pire_baisse(eq: np.ndarray) -> float:
    e = np.r_[1.0, eq]
    return float((1.0 - e / np.maximum.accumulate(e)).max())


def plus_longue_baisse_jours(eq: np.ndarray, dates, debut=None) -> float:
    """Plus longue période (en jours) passée sous un ancien sommet du capital : du sommet jusqu'à son retour (ou la fin).

    eq : capital après chaque trade ; dates : sorties des trades ; debut : début de la stratégie (première entrée), où le
    capital vaut 1. Le temps passé AU sommet, sans baisse, ne compte pas (audit du 30 nov. 2026 : avant, deux gains
    espacés de cinq mois comptaient pour cinq mois de baisse, et le décompte partait de la première sortie).
    Mesure aux seules sorties de trades : les pertes latentes pendant un trade ne sont pas vues."""
    if not len(eq):
        return 0.0
    t = pd.to_datetime(pd.Series(list(dates))).to_numpy()
    t0 = pd.Timestamp(debut).tz_localize(None).to_datetime64() if debut is not None else t[0]
    sommet, t_sommet, sous, pire = 1.0, t0, False, 0.0
    for v, ti in zip(eq, t):
        if v >= sommet:
            if sous:
                pire = max(pire, (ti - t_sommet) / np.timedelta64(1, "D"))
            sommet, t_sommet, sous = v, ti, False
        else:
            sous = True
    if sous:
        pire = max(pire, (t[-1] - t_sommet) / np.timedelta64(1, "D"))
    return float(pire)


def kelly(r) -> float:
    r = np.asarray(r, float)
    m2 = float(np.mean(r ** 2)) if len(r) else 0.0
    return float(np.mean(r)) / m2 if m2 > 0 else float("nan")


def kelly_exact(r) -> float:
    """f ≥ 0 qui maximise E[log(1 + f·R)] (1 + f·R > 0 pour tous les trades) ; 0 si m ≤ 0."""
    r = np.asarray(r, float)
    if not len(r) or r.mean() <= 0:
        return 0.0
    if r.min() >= 0:
        return float("inf")
    lo, hi = 0.0, (1.0 / -r.min()) * (1 - 1e-12)
    for _ in range(200):                     # E[R / (1 + f·R)] décroît strictement : bissection
        f = 0.5 * (lo + hi)
        if np.mean(r / (1 + f * r)) > 0:
            lo = f
        else:
            hi = f
    return float(lo)


def tirage_episodes(groupes: list[np.ndarray], rng) -> np.ndarray:
    """Un historique alternatif : autant d'épisodes que dans le passé, tirés avec remise et gardés entiers."""
    return np.concatenate([groupes[k] for k in rng.integers(len(groupes), size=len(groupes))])


def simulations(r, ep, f: float, n: int = N_SIM, graine: int = 0) -> dict:
    """Historiques alternatifs par épisodes entiers (audit du 30 nov. 2026 : avant, les épisodes étaient tirés jusqu'à
    retrouver le nombre de trades du passé et le dernier était coupé)."""
    r, ep = np.asarray(r, float), np.asarray(ep, int)
    groupes = [r[ep == k] for k in range(int(ep.max()) + 1)] if len(r) else []
    rng = np.random.default_rng(graine)
    finals, baisses, tailles = np.empty(n), np.empty(n), np.empty(n)
    for s in range(n):
        tir = tirage_episodes(groupes, rng)
        eq = courbe(tir, f)
        finals[s], baisses[s], tailles[s] = eq[-1], pire_baisse(eq), len(tir)
    return {"median": float(np.median(finals)), "p5": float(np.percentile(finals, 5)),
            "p_baisse": float(np.mean(baisses >= SEUIL_BAISSE)), "p_ruine": float(np.mean(baisses >= SEUIL_RUINE)),
            "trades_p5": float(np.percentile(tailles, 5)), "trades_p95": float(np.percentile(tailles, 95))}


def analyser(trades: list[dict], niveaux=NIVEAUX, n: int = N_SIM) -> dict | None:
    if len(trades) < 2:
        return None
    tr = sorted(trades, key=lambda t: str(t["t_sortie"]))
    r = np.array([t["R"] for t in tr], float)
    d = np.array([t["d"] for t in tr], float)
    ep = episodes([t["t_entree"] for t in tr])
    debut, fin = pd.Timestamp(min(str(t["t_entree"]) for t in tr)), pd.Timestamp(str(tr[-1]["t_sortie"]))
    annees = max((fin - debut).days / 365.25, 1e-9)
    lo, hi = ic_episodes(r, ep)
    m2 = float(np.mean(r ** 2))
    out = {"n": len(r), "episodes": int(ep.max()) + 1, "debut": str(debut)[:10], "fin": str(fin)[:10],
           "annees": annees, "r": float(r.mean()), "lo": lo, "hi": hi, "kelly": kelly(r),
           "kelly_bas": lo / m2 if m2 > 0 else float("nan"), "kelly_exact": kelly_exact(r),
           "kelly_exact_bas": kelly_exact(r - (r.mean() - lo)) if lo == lo else float("nan"), "niveaux": []}
    for f in niveaux:
        eq = courbe(r, f)
        taille = f / d
        out["niveaux"].append({
            "f": f, "final": float(eq[-1]), "annuel": float(eq[-1] ** (1 / annees) - 1) if eq[-1] > 0 else -1.0,
            "pire_baisse": pire_baisse(eq),
            "duree_baisse": plus_longue_baisse_jours(eq, [t["t_sortie"] for t in tr], debut),
            "taille_med": float(np.median(taille)), "taille_max": float(taille.max()),
            **simulations(r, ep, f, n)})
    return out


def e_capital(x: float, capital: float = CAPITAL_EUR) -> str:
    return f"{x * capital:,.0f}".replace(",", " ") + " €"


def section(strategies: dict[str, list[dict]], capital: float = CAPITAL_EUR, n: int = N_SIM) -> list[str]:
    def p_(x):
        return "n.d." if x != x else f"{x * 100:+.1f}".replace(".", ",") + " %"

    def q_(x):
        return "n.d." if x != x else f"{x * 100:.1f}".replace(".", ",") + " %"

    def e_(x):
        return f"{x * capital:,.0f}".replace(",", " ") + " €"

    def r_(x):
        return "n.d." if x != x else f"{x:+.2f}".replace(".", ",") + " R"

    L = ["## Gestion du risque : simulation en euros",
         f"Capital {e_(1)} (dépôt Kraken). Plafonds de perte par trade décidés le 30 nov. 2026 selon la solidité de la "
         "lecture : 5 €, 10 € et 25 €, soit 1 %, 2 % et 5 % ; le suivi papier, lui, se lit en R. Risque fixe en part du "
         "capital courant, R du backtest nets de frais et de glissement. Simulations : "
         f"{n} historiques alternatifs, épisodes de marché entiers tirés au sort. « Ruine » : le capital passe un "
         f"jour sous la moitié de son sommet ({q_(SEUIL_RUINE)} de baisse). Taille de position = risque / distance au stop.", ""]
    for nom, tr in strategies.items():
        a = analyser(tr, n=n)
        if a is None:
            L += [f"**{nom}** : pas assez de trades.", ""]
            continue
        x0 = a["niveaux"][0] if a["niveaux"] else {}
        L.append(f"**{nom}** : {a['n']} trades ({a['episodes']} épisodes), du {a['debut']} au {a['fin']} ; "
                 f"{r_(a['r'])} par trade, intervalle {r_(a['lo'])} à {r_(a['hi'])}. Kelly : approximation "
                 f"m/E[R²] {q_(a['kelly'])}, maximum exact de E[log(1 + f·R)] {q_(a['kelly_exact'])} du capital par "
                 f"trade ; sur la borne basse de l'intervalle : {q_(a['kelly_bas'])} et {q_(a['kelly_exact_bas'])}"
                 + (" (aucun niveau de risque n'est démontré profitable)." if a["kelly_bas"] < 0 else ".")
                 + (f" Simulations : {a['episodes']} épisodes entiers par historique, soit {x0['trades_p5']:.0f} à "
                    f"{x0['trades_p95']:.0f} trades (5 à 95 % des cas)." if x0 else ""))
        L.append("")
        L.append("| Risque par trade | Capital final (historique) | Par an | Pire baisse | Plus longue baisse | "
                 "Simulations : médiane | 5 % des cas sous | Baisse ≥ 20 % | Ruine | Position médiane (max) |")
        L.append("|---|---|---|---|---|---|---|---|---|---|")
        for x in a["niveaux"]:
            levier = " ⚠ levier" if x["taille_max"] > 1 else ""
            niveau = f"{x['f'] * 100:.2f}".replace(".", ",").rstrip("0").rstrip(",") + " %"
            L.append(f"| {niveau} ({e_(x['f'])}) | {e_(x['final'])} | {p_(x['annuel'])} | {q_(x['pire_baisse'])} | "
                     f"{x['duree_baisse']:.0f} j | {e_(x['median'])} | {e_(x['p5'])} | {q_(x['p_baisse'])} | "
                     f"{q_(x['p_ruine'])} | {q_(x['taille_med'])} ({q_(x['taille_max'])}){levier} |")
        L.append("")
    L.append("- Lecture : doubler le risque double les gains comme les pertes. Comme aucune espérance n'est démontrée "
             "supérieure à zéro (borne basse de Kelly négative), un risque plus élevé multiplie surtout l'incertitude : "
             "regarder le cas défavorable (5 %) et la probabilité de baisse, pas le capital médian. Tant qu'aucune "
             "stratégie n'a fait ses preuves hors échantillon, chaque cran de risque agrandit surtout la perte possible.")
    L.append("- ⚠ levier : la position dépasse le capital pour au moins un trade (stop très proche). Le levier ne "
             "change pas la perte au stop, fixée par la taille et la distance du stop ; il permet seulement une "
             "position plus grande que la marge.")
    L.append("")
    return L
