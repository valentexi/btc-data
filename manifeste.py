# -*- coding: utf-8 -*-
"""
Manifeste de reproduction d'un rapport (29 nov. 2026).

Chaque lancement de `backtest.py` et de `papier.py` écrit `rapport/manifeste_<nom>.json` :
- code : SHA du commit (GITHUB_SHA en CI, sinon `git rev-parse HEAD`) et fichiers de code modifiés non commités ;
- environnement : versions de Python, numpy, pandas ;
- paramètres : hypothèses d'exécution, seuils, fenêtres, nombre de tirages et graine des tirages au sort ;
- données : empreinte SHA-256 de chaque fichier lu ;
- résultat : empreinte du rapport sans sa ligne de date.
L'identifiant de reproduction (12 caractères) résume code, environnement, paramètres et données.

Reproduire : le robot enregistre données et rapports dans le même commit, juste après les avoir calculés. Prendre ce
commit (`git checkout <commit>`), installer `requirements-verrou.txt`, relancer le script : l'identifiant et
l'empreinte du résultat doivent être identiques (les tirages au sort utilisent une graine fixe).
"""
from __future__ import annotations

import glob
import hashlib
import json
import os
import platform
import subprocess

from outils import DATA, RACINE, RAPPORT

GRAINE = 0          # graine de tous les tirages au sort (stats.ic_episodes, stats.tests_multiples, risque.simulations)


def _git(*args: str) -> str:
    try:
        return subprocess.run(["git", *args], cwd=RACINE, capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:  # noqa: BLE001 - hors dépôt Git : on le dit
        return ""


def empreinte_fichier(chemin_: str) -> str:
    h = hashlib.sha256()
    with open(chemin_, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def empreinte_texte(texte: str) -> str:
    """Empreinte d'un rapport sans sa première ligne (titre daté)."""
    return hashlib.sha256(texte.split("\n", 1)[-1].encode("utf-8")).hexdigest()


def fichiers_donnees(motifs: tuple[str, ...]) -> dict[str, str]:
    out = {}
    for m in motifs:
        for p in sorted(glob.glob(os.path.join(DATA, m)) if not os.path.isabs(m) else glob.glob(m)):
            if os.path.isfile(p):
                out[os.path.relpath(p, os.path.dirname(DATA))] = empreinte_fichier(p)
    return out


def construire(nom: str, parametres: dict, donnees: dict[str, str], texte: str | None = None) -> dict:
    import numpy
    import pandas
    sha = os.environ.get("GITHUB_SHA") or _git("rev-parse", "HEAD")
    modifies = [x[3:] for x in _git("status", "--porcelain").splitlines() if x[3:].endswith(".py")]
    env = {"python": platform.python_version(), "numpy": numpy.__version__, "pandas": pandas.__version__}
    coeur = {"code": sha, "code_modifie": modifies, "environnement": env, "parametres": parametres,
             "donnees": donnees}
    ident = hashlib.sha256(json.dumps(coeur, sort_keys=True, default=str).encode()).hexdigest()[:12]
    return {"rapport": nom, "identifiant": ident, **coeur,
            "empreinte_resultat": empreinte_texte(texte) if texte is not None else None}


def ecrire(m: dict) -> str:
    os.makedirs(RAPPORT, exist_ok=True)
    p = os.path.join(RAPPORT, f"manifeste_{m['rapport']}.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=1, sort_keys=True, default=str)
    return p


def ligne(m: dict) -> str:
    code = (m["code"] or "inconnu")[:7] + (" + code modifié non commité" if m["code_modifie"] else "")
    return (f"Identifiant de reproduction : `{m['identifiant']}` (code {code}, Python {m['environnement']['python']}, "
            f"pandas {m['environnement']['pandas']}, {len(m['donnees'])} fichiers de données, graine {GRAINE}) ; "
            f"détail dans `rapport/manifeste_{m['rapport']}.json`.")


def parametres_backtest() -> dict:
    import backtest
    import risque
    import simulation
    import stats
    import verifications
    return {
        "execution": simulation.HYPOTHESES,
        "backtest": {k: getattr(backtest, k) for k in ("STOP", "OBJECTIF", "DUREE", "M1", "M2", "BARRES_MAX", "TOUCHE",
                                                       "MARGE_STOP", "MARGE_CASSURE", "RETARD_JOURS", "ATR_N",
                                                       "LARGEURS_ATR", "VOL_FENETRE", "REGIMES", "MIN_PAPIER")},
        "statistiques": {k: getattr(stats, k) for k in ("N_TIRAGES", "MIN_TRADES", "MIN_EPISODES", "BLOC_MOYEN_J",
                                                        "N_TIRAGES_SPA")} | {"graine": GRAINE},
        "risque": {k: getattr(risque, k) for k in ("NIVEAUX", "CAPITAL_EUR", "SEUIL_BAISSE", "SEUIL_RUINE", "N_SIM")},
        "verifications": {k: getattr(verifications, k) for k in ("COUPURES_J", "DEBUTS_ANS")},
    }
