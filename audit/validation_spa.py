#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Validation indépendante de stats.tests_multiples (audit du moteur, 30 nov. 2026).

1. Seconde implémentation, écrite d'après les articles et non d'après stats.py :
   - White (2000), Reality Check : V = max_k √n·d̄_k ; V* = max_k √n·(d̄*_k − d̄_k) ; p = P*(V* ≥ V) ;
   - Hansen (2005), SPA studentisé : T = max(max_k √n·d̄_k / ω̂_k, 0) ; Z*_k = d̄*_k − g(d̄_k) avec
     g_c(x) = x·1{x ≥ −(ω̂_k/√n)·√(2 log log n)} (« consistant »), g_l(x) = max(x, 0) et g_u(x) = x ; p = P*(T* ≥ T) ;
   - ω̂²_k par le noyau du bootstrap stationnaire (Politis et Romano 1994, Hansen 2005 éq. 6) :
     γ̂_0 + 2 Σ κ(n, i) γ̂_i, κ(n, i) = (1 − i/n)(1 − q)^i + (i/n)(1 − q)^(n−i), q = 1 / longueur moyenne des blocs ;
     stats.py estime ω̂ par l'écart-type des moyennes bootstrap (les deux convergent vers la même valeur) ;
   - tirages générés autrement (saut avec probabilité q à chaque jour, sinon jour suivant, circulaire).
2. Données synthétiques : séries journalières éparses (une sortie de trade 3 % des jours, R gaussien), pour les cas
   demandés : aucune stratégie rentable, une seule rentable, stratégies fortement corrélées, toutes perdantes, variances
   très différentes ; plus « une rentable parmi des perdantes » et « une rentable peu volatile parmi des nulles très
   volatiles », où le SPA doit faire mieux que le Reality Check.

Limite : R gaussiens, sans grappes de volatilité ni queues épaisses ; le Bitcoin réel en a.
Comparaison à une implémentation tierce (paquet `arch` de K. Sheppard) : non faite, le paquet n'étant pas installé.

Usage : python audit/validation_spa.py [jeux_par_cas=400] [jeux_hypothese_nulle=1500]   (quelques minutes)
"""
from __future__ import annotations

import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stats import BLOC_MOYEN_J, tests_multiples  # noqa: E402

N_JOURS, N_REGLES = 2500, 30


def omega_noyau(X: np.ndarray, q: float) -> np.ndarray:
    """ω̂ de Hansen (2005) : variance de long terme pondérée par le noyau du bootstrap stationnaire."""
    n = len(X)
    Xc = X - X.mean(0)
    f = np.fft.rfft(Xc, 2 * n, axis=0)
    gam = np.fft.irfft(f * np.conj(f), axis=0)[:n] / n                    # autocovariances γ̂_0 .. γ̂_{n−1}
    i = np.arange(1, n)
    kap = (n - i) / n * (1 - q) ** i + i / n * (1 - q) ** (n - i)
    return np.sqrt(gam[0] + 2 * (kap[:, None] * gam[1:]).sum(0))


def indices_boucle(n: int, q: float, rng) -> np.ndarray:
    """Bootstrap stationnaire, version directe : chaque jour, saut vers un jour au hasard avec probabilité q."""
    idx = np.empty(n, int)
    idx[0] = rng.integers(n)
    saut, nouveau = rng.random(n) < q, rng.integers(n, size=n)
    for t in range(1, n):
        idx[t] = nouveau[t] if saut[t] else (idx[t - 1] + 1) % n
    return idx


def spa_independant(X, n_tirages: int = 1000, bloc_moyen: float = BLOC_MOYEN_J, graine: int = 12345) -> dict:
    X = np.asarray(X, float)
    X = X[:, X.std(0) > 0]
    n, _ = X.shape
    q, rng = 1.0 / bloc_moyen, np.random.default_rng(graine)
    d, w, rn = X.mean(0), omega_noyau(X, 1.0 / bloc_moyen), np.sqrt(n)
    Db = np.stack([X[indices_boucle(n, q, rng)].mean(0) for _ in range(n_tirages)])
    V, Vb = rn * d.max(), (rn * (Db - d)).max(1)
    T = max(float((rn * d / w).max()), 0.0)

    def p(g):
        Tb = np.maximum((rn * (Db - g) / w).max(1), 0.0)
        return float(np.mean(Tb >= T)) if T > 0 else 1.0
    seuil = -(w / rn) * np.sqrt(2 * np.log(np.log(n)))
    return {"p_rc": float(np.mean(Vb >= V)), "p_spa": p(np.where(d >= seuil, d, 0.0)),
            "p_spa_l": p(np.maximum(d, 0.0)), "p_spa_u": p(d)}


def serie(n: int, rng, moy_r: float = 0.0, p_trade: float = 0.03, echelle: float = 1.0, commun=None,
          rho: float = 0.0) -> np.ndarray:
    """R journalier épars : un trade sort certains jours ; R = moy_r + bruit ; facteur commun facultatif (corrélation)."""
    jours = rng.random(n) < p_trade if commun is None else commun[0]
    z = rng.standard_normal(n)
    if commun is not None:
        z = rho * commun[1] + np.sqrt(1 - rho ** 2) * z
    return np.where(jours, echelle * 1.2 * z + moy_r, 0.0)


def _correlees(g, n=N_JOURS, k=N_REGLES):
    jours, f = g.random(n) < 0.03, g.standard_normal(n)
    return np.column_stack([serie(n, g, commun=(jours, f), rho=0.9) for _ in range(k)])


n, k = N_JOURS, N_REGLES
CAS = {
    "aucune rentable (30 nulles)": lambda g: np.column_stack([serie(n, g) for _ in range(k)]),
    "variances très différentes, toutes nulles (×0,3 à ×4)":
        lambda g: np.column_stack([serie(n, g, echelle=e) for e in np.geomspace(0.3, 4, k)]),
    "30 nulles fortement corrélées (ρ = 0,9, mêmes jours)": _correlees,
    "toutes perdantes (−0,2 R par trade)": lambda g: np.column_stack([serie(n, g, -0.2) for _ in range(k)]),
    "une seule rentable (+0,5 R) parmi 29 nulles":
        lambda g: np.column_stack([serie(n, g, 0.5)] + [serie(n, g) for _ in range(k - 1)]),
    "une rentable (+0,5 R) parmi 29 nettement perdantes (−0,5 R)":
        lambda g: np.column_stack([serie(n, g, 0.5)] + [serie(n, g, -0.5) for _ in range(k - 1)]),
    "une rentable peu volatile (+0,15 R, ×0,3) parmi 29 nulles très volatiles (×4)":
        lambda g: np.column_stack([serie(n, g, 0.15, echelle=0.3)] + [serie(n, g, echelle=4) for _ in range(k - 1)]),
}
NULS = {"aucune rentable (30 nulles)", "variances très différentes, toutes nulles (×0,3 à ×4)",
        "30 nulles fortement corrélées (ρ = 0,9, mêmes jours)", "toutes perdantes (−0,2 R par trade)"}


def comparaison(nb: int = 3) -> list[str]:
    L = ["| Cas | Jeu | stats.py : RC | stats.py : SPA | Indépendant : RC | Indépendant : SPA (l / c / u) |",
         "|---|---|---|---|---|---|"]
    for nom, gen in CAS.items():
        for s in range(nb):
            X = gen(np.random.default_rng(50 + s))
            a, b = tests_multiples(X, n_tirages=1000, graine=s), spa_independant(X, 1000, graine=900 + s)
            L.append(f"| {nom} | {s + 1} | {a['p_rc']:.3f} | {a['p_spa']:.3f} | {b['p_rc']:.3f} | "
                     f"{b['p_spa_l']:.3f} / {b['p_spa']:.3f} / {b['p_spa_u']:.3f} |")
    return L


def etude(reps: int, reps_nul: int, n_tirages: int = 399) -> list[str]:
    L = ["| Cas | Jeux | Rejet à 5 % : Reality Check | Rejet à 5 % : SPA | p médiane RC / SPA |", "|---|---|---|---|---|"]
    for nom, gen in CAS.items():
        m = reps_nul if nom in NULS else reps
        P = np.array([[r["p_rc"], r["p_spa"]] for r in
                      (tests_multiples(gen(np.random.default_rng(1000 + s)), n_tirages=n_tirages, graine=s)
                       for s in range(m))])
        L.append(f"| {nom} | {m} | {np.mean(P[:, 0] < .05):.1%} | {np.mean(P[:, 1] < .05):.1%} | "
                 f"{np.median(P[:, 0]):.2f} / {np.median(P[:, 1]):.2f} |".replace(".", ","))
    return L


if __name__ == "__main__":
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    reps_nul = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
    t0 = time.time()
    print("## Même jeu de données, deux implémentations (1 000 tirages chacune, tirages indépendants)\n")
    print("\n".join(comparaison()))
    print(f"\n## Taux de rejet au seuil de 5 % ({N_JOURS} jours, {N_REGLES} règles, 399 tirages par test)\n")
    print("\n".join(etude(reps, reps_nul)))
    def e(m):
        return f"{100 * np.sqrt(0.05 * 0.95 / m):.1f}".replace(".", ",")
    print(f"\nErreur de Monte-Carlo sur un taux de 5 % : ±{e(reps_nul)} point avec {reps_nul} jeux, ±{e(reps)} avec "
          f"{reps}. Durée : {time.time() - t0:.0f} s ; graines fixes, résultat reproductible.")
