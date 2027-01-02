# Mode papier (02/01/2027 07:20 UTC)

Identifiant de reproduction : `de95448d7bc6` (code c12bb13, Python 3.12.16, pandas 3.1.1, 135 fichiers de données, graine 0) ; détail dans `rapport/manifeste_papier.json`.

Suivi automatique, sans argent réel. Déclencheurs, stops et objectifs suivis heure par heure ; clôtures jugées sur les bougies de 4 heures ; entrée théorique à l'ouverture de la bougie qui suit le déclencheur. Résultats nets de frais et de glissement. Dernière bougie connue : 2027-01-02 06:00 UTC.

Bougies utilisées : les plans créés depuis le 2026-11-15 à 19:00 UTC sont rejoués sur le **contrat perpétuel Kraken PF_XBTUSD** (le prix auquel un ordre serait exécuté) ; les plans antérieurs restent sur le prix au comptant de Coinbase, comme à leur enregistrement. Dernière bougie du contrat Kraken : 2027-01-02 06:00 UTC.

## Plans de Claude
- Enregistrés : 24. Entrés : 7 (clos 7, ouverts 0). En attente : 1. Expirés ou annulés sans entrée : 16. Abandonnés (condition non remplie) : 0.
- **Comptés au critère** (enregistrés avant leur entrée, jamais modifiés) : 6 clos, 33 % gagnants, -0,26 R par trade, -1,54 R au total (-1,07 €), intervalle à 95 % -0,31 R à -0,15 R. Ouverts et comptés : 0.
- Hors critère : P001 (enregistré après l'entrée).
- Tous les plans entrés, pour mémoire : 7 clos, 29 % gagnants, -0,36 R par trade, -2,54 R au total (-3,57 €), intervalle à 95 % -0,45 R à -0,15 R.

## Critère de passage en réel
Bilans à dates fixes : à 30, 60, 100 plans comptés clos, puis tous les 50. Un bilan est favorable si l'intervalle à 95 % (tirage par épisodes) est entièrement au-dessus de 0 R, donc meilleur que « ne rien faire », avec au moins 10 épisodes de marché distincts. Entre deux bilans, aucune conclusion.

- Prochain bilan à 30 plans comptés clos (6 pour l'instant).
- **Verdict : CRITÈRE NON ATTEINT, rester en mode papier.**

## Règles mécaniques inscrites d'office (sans jugement)
S4 : short quand le biais mécanique est ≤ −5. L7 : long quand il est ≥ +5. Plan identique au backtest (stop 4 %, objectif 6,5 %, 7 jours au plus), entrée à 0 h UTC, à l'ouverture qui suit la clôture du signal (même si le robot passe en retard, 24 h au plus), une position à la fois par règle. Elles servent d'étalon : le jugement de Claude n'a d'intérêt que s'il fait mieux qu'elles. Depuis le 28 nov. 2026, biais en version 2 (on-chain et macro de la veille).

CL (depuis la clôture du 28 nov. 2026, version 1) : configuration C-L du backtest telle quelle, long quand la clôture journalière casse le plus haut des 20 jours précédents ; stop 1,5 % sous le niveau cassé (distance entre 1,5 % et 6 %, sinon pas de trade), moitié à 1,2 R, reste à 2,4 R, 5 jours au plus. Seule configuration avec un plateau de sensibilité au stop, sans avantage démontré au test global : suivie pour accumuler des trades, pas parce qu'elle est validée.

- S4 : 4 clos, 100 % gagnants, +1,52 R par trade, +6,10 R au total (15,24 €) ; ouverts 0.
- L7 : aucun plan clos ; ouverts 0.
- CL : aucun plan clos ; ouverts 0.
- Comparaison, plans clos : Claude (comptés) -0,26 R sur 6 ; règles +1,52 R sur 4. Pour mémoire, long systématique à chaque plan de Claude -0,41 R, short systématique +0,43 R.

## Largeur des stops face à la volatilité
Stop initial rapporté à l'ATR des bougies de 4 heures (14 bougies closes avant l'entrée) : à 1, le stop est aussi large qu'une bougie de 4 h moyenne, et un mouvement ordinaire peut l'atteindre. MFE : meilleure avance pendant le trade ; MAE : pire recul, en R (1 R = distance au stop). Diagnostic seulement : rien ici ne change les résultats ni le critère. Repère : stop d'au moins 1,0 ATR.

- Plans entrés : 11, dont 4 avec un stop sous 1,0 ATR. Plans clos : stop étroit -0,16 R sur 4, stop large +0,60 R sur 7. Trop peu de plans pour conclure : à relire au premier bilan.

| Plan | Groupe | Sens | État | Motif | Résultat | Stop | ATR 4 h | Stop / ATR | MFE | MAE |
|---|---|---|---|---|---|---|---|---|---|---|
| P024 | Claude | short | clos | stop | -1,00 R | 3,04 % | 2,00 % | 1,52 | 0,24 R | 1,32 R |
| P022 | Claude | short | clos | durée | +0,71 R | 3,44 % | 1,74 % | 1,98 | 0,81 R | 0,58 R |
| S4-2026-12-04 | règle | short | clos | objectif | +1,52 R | 4,00 % | 6,39 % | 0,63 ⚠ | 1,93 R | 0,26 R |
| S4-2026-12-03 | règle | short | clos | objectif | +1,52 R | 4,00 % | 3,73 % | 1,07 | 1,87 R | 0,37 R |
| S4-2026-12-02 | règle | short | clos | objectif | +1,52 R | 4,00 % | 1,80 % | 2,22 | 2,95 R | 0,30 R |
| P019 | Claude | short | clos | objectif 1 puis durée | +0,91 R | 2,54 % | 1,69 % | 1,50 | 2,01 R | 0,52 R |
| P018 | Claude | short | clos | stop | -1,00 R | 1,85 % | 2,22 % | 0,83 ⚠ | 0,17 R | 1,78 R |
| P015 | Claude | short | clos | stop | -1,00 R | 2,17 % | 2,81 % | 0,77 ⚠ | 0,57 R | 2,18 R |
| S4-2026-11-15 | règle | short | clos | objectif | +1,52 R | 4,00 % | 2,44 % | 1,64 | 2,31 R | 0,13 R |
| P007 | Claude | short | clos | durée | -0,16 R | 2,50 % | 2,64 % | 0,95 ⚠ | 0,65 R | 0,81 R |
| P001 | Claude | long | clos | stop | -1,00 R | 3,94 % | 1,65 % | 2,38 | 0,21 R | 1,02 R |

Plans en attente (entrée prévue, ATR actuel) :
- P025 (short) : stop 3,96 %, ATR 4 h 2,11 %, soit 1,87 ATR.

## Par configuration et par jour d'entrée
Plans clos seulement ; pour Claude, plans comptés au critère. À lire au premier bilan (30 plans) : avec quelques plans par ligne, ces moyennes ne veulent rien dire.

| Groupe | Plans clos | R moyen | Total | Ouverts |
|---|---|---|---|---|
| Claude, tous les plans comptés | 6 | -0,26 R | -1,54 R | 0 |
| Claude · D-S : short sur rebond raté | 6 | -0,26 R | -1,54 R | 0 |
| Claude · entrées en semaine | 3 | -0,36 R | -1,09 R | 0 |
| Claude · entrées le week-end | 3 | -0,15 R | -0,46 R | 0 |
| Claude · régime baissier agité à la création | 6 | -0,26 R | -1,54 R | 0 |
| Claude · créés avant la méthode 3.2 (29 nov. 2026) | 4 | -0,31 R | -1,25 R | 0 |
| Claude · méthode 3.2 et suivantes (stop d'au moins 1 ATR) | 2 | -0,15 R | -0,29 R | 0 |
| Claude · méthode 3.4 | 2 | -0,15 R | -0,29 R | 0 |
| Règle S4 | 4 | +1,52 R | +6,10 R | 0 |
| Règle S4 · entrées en semaine | 3 | +1,52 R | +4,57 R | 0 |
| Règle S4 · entrées le week-end | 1 | +1,52 R | +1,52 R | 0 |
| Règle L7 | 0 | n.d. | n.d. | 0 |
| Règle CL | 0 | n.d. | n.d. | 0 |

## Scénarios à 7 jours : justesse des probabilités
Chaque analyse donne trois probabilités (baissier, neutre, haussier) séparées par deux seuils de prix. À l'échéance, le robot regarde où le prix a fini. Une prévision ne compte que si elle a été enregistrée dans les 6 heures suivant l'analyse.

- Enregistrées : 48. Résolues : 40 (comptées : 40). En cours : 8.
- Probabilité moyenne donnée à l'issue qui s'est réalisée : 37 % (au hasard : 33 %).
- Score de Brier moyen : 0,62 (0 = parfait ; 0,67 = trois issues à 33 % ; au-dessus de 0,67 : pire que de ne rien savoir).
- L'issue jugée la plus probable s'est réalisée dans 52 % des cas.

| Issue | Probabilité moyenne annoncée | Fréquence observée |
|---|---|---|
| baissier | 36 % | 40 % |
| neutre | 43 % | 45 % |
| haussier | 22 % | 15 % |

| Série | Résolues comptées | Indépendantes | Probabilité donnée à l'issue | Brier |
|---|---|---|---|---|
| analyses à la demande | 14 | 3 | 39 % | 0,57 |
| veille quotidienne | 26 | 4 | 35 % | 0,65 |

- Prévisions indépendantes (qui ne se recouvrent pas) parmi les comptées résolues : 6. **Aucune conclusion avant 20 prévisions comptées résolues.**

| Prévision | Créée (UTC) | Échéance (UTC) | Seuils | Baissier / neutre / haussier | État | Prix | Issue | Probabilité donnée | Comptée |
|---|---|---|---|---|---|---|---|---|---|
| SV20270102 | 2027-01-02 06:42 | 2027-01-09 06:42 | 41 568 € (44 000 $) et 47 237 € (50 000 $) | 38 % / 45 % / 17 % | en cours | 44 625 € (47 236 $) | neutre (provisoire) |  | oui |
| SV20270101 | 2027-01-01 06:43 | 2027-01-08 06:43 | 43 930 € (46 500 $) et 49 598 € (52 500 $) | 38 % / 44 % / 18 % | en cours | 44 625 € (47 236 $) | neutre (provisoire) |  | oui |
| SV20261231 | 2026-12-31 06:42 | 2027-01-07 06:42 | 45 347 € (48 000 $) et 51 488 € (54 500 $) | 33 % / 47 % / 20 % | en cours | 44 625 € (47 236 $) | baissier (provisoire) |  | oui |
| SV20261230 | 2026-12-30 06:42 | 2027-01-06 06:42 | 43 458 € (46 000 $) et 48 654 € (51 500 $) | 37 % / 45 % / 18 % | en cours | 44 625 € (47 236 $) | neutre (provisoire) |  | oui |
| SV20261229 | 2026-12-29 06:41 | 2027-01-05 06:41 | 43 458 € (46 000 $) et 49 126 € (52 000 $) | 35 % / 46 % / 19 % | en cours | 44 625 € (47 236 $) | neutre (provisoire) |  | oui |
| SV20261228 | 2026-12-28 06:41 | 2027-01-04 06:41 | 42 985 € (45 500 $) et 48 654 € (51 500 $) | 37 % / 45 % / 18 % | en cours | 44 625 € (47 236 $) | neutre (provisoire) |  | oui |
| SV20261227 | 2026-12-27 06:41 | 2027-01-03 06:41 | 44 402 € (47 000 $) et 48 654 € (51 500 $) | 36 % / 45 % / 19 % | en cours | 44 625 € (47 236 $) | neutre (provisoire) |  | oui |
| SV20261226 | 2026-12-26 06:41 | 2027-01-02 06:41 | 44 402 € (47 000 $) et 48 181 € (51 000 $) | 36 % / 45 % / 19 % | en cours | 44 625 € (47 236 $) | neutre (provisoire) |  | oui |
| SV20261225 | 2026-12-25 06:42 | 2027-01-01 06:42 | 44 875 € (47 500 $) et 49 126 € (52 000 $) | 33 % / 45 % / 22 % | résolu | 46 437 € (49 153 $) | neutre | 45 % | oui |
| SV20261224 | 2026-12-24 06:41 | 2026-12-31 06:41 | 42 985 € (45 500 $) et 47 237 € (50 000 $) | 35 % / 45 % / 20 % | résolu | 48 250 € (51 072 $) | haussier | 20 % | oui |
| SV20261223 | 2026-12-23 06:41 | 2026-12-30 06:41 | 42 513 € (45 000 $) et 46 292 € (49 000 $) | 36 % / 44 % / 20 % | résolu | 45 203 € (47 848 $) | neutre | 44 % | oui |
| SV20261222 | 2026-12-22 06:41 | 2026-12-29 06:41 | 40 151 € (42 500 $) et 44 402 € (47 000 $) | 40 % / 43 % / 17 % | résolu | 46 375 € (49 088 $) | haussier | 17 % | oui |
| SV20261221 | 2026-12-21 06:41 | 2026-12-28 06:41 | 40 624 € (43 000 $) et 45 820 € (48 500 $) | 38 % / 43 % / 19 % | résolu | 45 866 € (48 549 $) | haussier | 19 % | oui |
| SV20261220 | 2026-12-20 06:42 | 2026-12-27 06:42 | 42 041 € (44 500 $) et 46 292 € (49 000 $) | 38 % / 43 % / 19 % | résolu | 46 533 € (49 255 $) | haussier | 19 % | oui |
| SV20261219 | 2026-12-19 06:43 | 2026-12-26 06:43 | 42 513 € (45 000 $) et 46 292 € (49 000 $) | 38 % / 42 % / 20 % | résolu | 46 275 € (48 982 $) | neutre | 42 % | oui |
| SV20261218 | 2026-12-18 06:42 | 2026-12-25 06:42 | 39 679 € (42 000 $) et 44 875 € (47 500 $) | 38 % / 43 % / 19 % | résolu | 46 614 € (49 341 $) | haussier | 19 % | oui |
| SV20261217 | 2026-12-17 06:41 | 2026-12-24 06:41 | 40 151 € (42 500 $) et 44 875 € (47 500 $) | 38 % / 42 % / 20 % | résolu | 44 505 € (47 108 $) | neutre | 42 % | oui |
| SV20261216 | 2026-12-16 06:45 | 2026-12-23 06:45 | 39 679 € (42 000 $) et 44 402 € (47 000 $) | 40 % / 41 % / 19 % | résolu | 44 392 € (46 989 $) | neutre | 41 % | oui |
| SV20261215 | 2026-12-15 06:41 | 2026-12-22 06:41 | 39 679 € (42 000 $) et 43 930 € (46 500 $) | 38 % / 42 % / 20 % | résolu | 43 273 € (45 804 $) | neutre | 42 % | oui |
| SV20261214 | 2026-12-14 06:41 | 2026-12-21 06:41 | 42 985 € (45 500 $) et 46 764 € (49 500 $) | 37 % / 42 % / 21 % | résolu | 43 026 € (45 543 $) | neutre | 42 % | oui |
| SV20261213 | 2026-12-13 06:42 | 2026-12-20 06:42 | 43 458 € (46 000 $) et 48 181 € (51 000 $) | 36 % / 43 % / 21 % | résolu | 43 902 € (46 470 $) | neutre | 43 % | oui |
| SV20261212 | 2026-12-12 06:42 | 2026-12-19 06:42 | 42 985 € (45 500 $) et 47 237 € (50 000 $) | 38 % / 42 % / 20 % | résolu | 44 302 € (46 894 $) | neutre | 42 % | oui |
| SV20261211 | 2026-12-11 06:41 | 2026-12-18 06:41 | 41 568 € (44 000 $) et 46 292 € (49 000 $) | 38 % / 41 % / 21 % | résolu | 42 209 € (44 678 $) | neutre | 41 % | oui |
| SV20261210 | 2026-12-10 06:41 | 2026-12-17 06:41 | 43 930 € (46 500 $) et 48 181 € (51 000 $) | 37 % / 41 % / 22 % | résolu | 42 555 € (45 045 $) | baissier | 37 % | oui |
| SV20261209 | 2026-12-09 06:41 | 2026-12-16 06:41 | 42 513 € (45 000 $) et 47 237 € (50 000 $) | 36 % / 42 % / 22 % | résolu | 42 295 € (44 769 $) | baissier | 36 % | oui |
| SV20261208 | 2026-12-08 06:41 | 2026-12-15 06:41 | 42 513 € (45 000 $) et 47 237 € (50 000 $) | 37 % / 40 % / 23 % | résolu | 42 647 € (45 142 $) | neutre | 40 % | oui |
| SV20261207 | 2026-12-07 06:41 | 2026-12-14 06:41 | 42 985 € (45 500 $) et 48 181 € (51 000 $) | 38 % / 40 % / 22 % | résolu | 44 711 € (47 327 $) | neutre | 40 % | oui |
| SV20261206 | 2026-12-06 06:41 | 2026-12-13 06:41 | 38 734 € (41 000 $) et 44 402 € (47 000 $) | 37 % / 41 % / 22 % | résolu | 45 292 € (47 942 $) | haussier | 22 % | oui |
| SV20261205 | 2026-12-05 06:40 | 2026-12-12 06:40 | 38 262 € (40 500 $) et 45 820 € (48 500 $) | 33 % / 42 % / 25 % | résolu | 44 817 € (47 439 $) | neutre | 42 % | oui |
| SC037 | 2026-12-04 16:07 | 2026-12-11 16:07 | 45 347 € (48 000 $) et 51 960 € (55 000 $) | 30 % / 47 % / 23 % | résolu | 44 101 € (46 681 $) | baissier | 30 % | oui |
| SV20261204 | 2026-12-04 06:41 | 2026-12-11 06:41 | 46 292 € (49 000 $) et 51 488 € (54 500 $) | 38 % / 40 % / 22 % | résolu | 44 033 € (46 609 $) | baissier | 38 % | oui |
| SC036 | 2026-12-03 18:52 | 2026-12-10 18:52 | 45 347 € (48 000 $) et 52 433 € (55 500 $) | 30 % / 45 % / 25 % | résolu | 44 595 € (47 204 $) | baissier | 30 % | oui |
| SV20261203 | 2026-12-03 06:44 | 2026-12-10 06:44 | 52 433 € (55 500 $) et 55 739 € (59 000 $) | 35 % / 43 % / 22 % | résolu | 46 171 € (48 872 $) | baissier | 35 % | oui |
| SV20261202 | 2026-12-02 06:41 | 2026-12-09 06:41 | 54 795 € (58 000 $) et 58 101 € (61 500 $) | 36 % / 42 % / 22 % | résolu | 44 784 € (47 404 $) | baissier | 36 % | oui |
| SV20261201 | 2026-12-01 06:43 | 2026-12-08 06:43 | 55 267 € (58 500 $) et 58 573 € (62 000 $) | 37 % / 40 % / 23 % | résolu | 44 425 € (47 024 $) | baissier | 37 % | oui |
| SV20261130 | 2026-11-30 06:45 | 2026-12-07 06:45 | 54 795 € (58 000 $) et 58 573 € (62 000 $) | 38 % / 37 % / 25 % | résolu | 44 564 € (47 171 $) | baissier | 38 % | oui |
| SC034 | 2026-11-30 00:12 | 2026-12-07 00:12 | 53 377 € (56 500 $) et 59 991 € (63 500 $) | 33 % / 45 % / 22 % | résolu | 43 827 € (46 391 $) | baissier | 33 % | oui |
| SC032 | 2026-11-26 22:05 | 2026-12-03 22:05 | 53 377 € (56 500 $) et 59 991 € (63 500 $) | 35 % / 43 % / 22 % | résolu | 48 428 € (51 261 $) | baissier | 35 % | oui |
| SC030 | 2026-11-26 06:39 | 2026-12-03 06:39 | 52 905 € (56 000 $) et 60 935 € (64 500 $) | 32 % / 46 % / 22 % | résolu | 56 021 € (59 298 $) | neutre | 46 % | oui |
| SC028 | 2026-11-25 17:23 | 2026-12-02 17:23 | 51 960 € (55 000 $) et 58 573 € (62 000 $) | 33 % / 47 % / 20 % | résolu | 56 342 € (59 638 $) | neutre | 47 % | oui |
| SC026 | 2026-11-24 10:16 | 2026-12-01 10:16 | 52 905 € (56 000 $) et 60 463 € (64 000 $) | 30 % / 50 % / 20 % | résolu | 57 274 € (60 625 $) | neutre | 50 % | oui |
| SC025 | 2026-11-23 15:20 | 2026-11-30 15:20 | 55 739 € (59 000 $) et 63 297 € (67 000 $) | 28 % / 50 % / 22 % | résolu | 56 018 € (59 295 $) | neutre | 50 % | oui |
| SC023 | 2026-11-21 16:49 | 2026-11-28 16:49 | 53 377 € (56 500 $) et 59 991 € (63 500 $) | 30 % / 47 % / 23 % | résolu | 56 161 € (59 446 $) | neutre | 47 % | oui |
| SC019 | 2026-11-19 15:08 | 2026-11-26 15:08 | 57 629 € (61 000 $) et 62 352 € (66 000 $) | 30 % / 45 % / 25 % | résolu | 57 284 € (60 636 $) | baissier | 30 % | oui |
| SC018 | 2026-11-18 14:51 | 2026-11-25 14:51 | 57 629 € (61 000 $) et 62 352 € (66 000 $) | 33 % / 45 % / 22 % | résolu | 55 317 € (58 553 $) | baissier | 33 % | oui |
| SC017 | 2026-11-17 14:28 | 2026-11-24 14:28 | 58 573 € (62 000 $) et 63 297 € (67 000 $) | 33 % / 42 % / 25 % | résolu | 57 012 € (60 347 $) | baissier | 33 % | oui |
| SC016 | 2026-11-16 12:39 | 2026-11-23 12:39 | 58 573 € (62 000 $) et 62 825 € (66 500 $) | 42 % / 35 % / 23 % | résolu | 57 957 € (61 347 $) | baissier | 42 % | oui |
| SC015 | 2026-11-15 16:00 | 2026-11-22 16:00 | 58 573 € (62 000 $) et 64 100 € (67 850 $) | 45 % / 35 % / 20 % | résolu | 57 439 € (60 799 $) | baissier | 45 % | oui |

## Intégrité du registre
Aucune modification détectée sur les 79 lignes enregistrées (`papier/registre.csv`).

## Annulations
- P009 : demandée pour 2026-11-18T14:51, effective le 2026-11-18 18:49 UTC (Gain/risque au dernier objectif 1,49 frais compris (sous 1,5) : remplacé par P010 (objectif 2 à 61 800 $)).
- P010 : demandée pour 2026-11-19T15:08, effective le 2026-11-19 15:09 UTC (Condition éliminatoire du short ACTIVE au relevé du 19 nov. 13:57 UTC (financement Kraken négatif, prix à 1,7 % du plus bas des 90 jours, peur extrême) : remplacé par P011, mêmes niveaux, sous condition de financement positif ou nul).
- P023 : demandée pour 2026-12-19T06:43, effective le 2026-12-19 06:44 UTC (Veille du 19 déc. : série de six séances de sorties des ETF arrêtée le 18 déc. (+12,55 M$, SoSoValue via Bloomingbit), condition éliminatoire du short ; et prix monté au-dessus du stop (46 900 $) avant toute entrée (plus haut Kraken 47 175 $ hors mèche de 54 800 $ à 1 h UTC ; prix de marque 47 069 $ à 5 h 50 UTC) : thèse du rebond raté invalidée).

## Détail des plans de Claude
| Plan | Créé (UTC) | Enregistré (UTC) | Sens | État | Entrée | Sortie | Motif | Résultat | En euros | Compté | Configuration | Bougies |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P025 | 2027-01-02T06:42 | 2027-01-02 06:43 | short | en attente du déclencheur |  |  |  | n.d. |  | – | D-S | contrat Kraken |
| P024 | 2026-12-22T06:41 | 2026-12-22 06:42 | short | clos | 2026-12-22 12:00 à 42 726 € (45 225 $) | 2026-12-22 20:00 | stop | -1,00 R | -4,94 € | oui | D-S | contrat Kraken |
| P023 | 2026-12-18T06:42 | 2026-12-18 06:43 | short | annulé avant entrée |  |  |  | n.d. |  | – | D-S | contrat Kraken |
| P022 | 2026-12-11T06:41 | 2026-12-11 06:42 | short | clos | 2026-12-12 20:00 à 45 116 € (47 755 $) | 2026-12-14 20:00 | durée | +0,71 R | 6,99 € | oui | D-S | contrat Kraken |
| P021 | 2026-12-04T16:07 | 2026-12-04 16:08 | short | expiré sans entrée |  |  |  | n.d. |  | – | D-S | contrat Kraken |
| P020 | 2026-11-30T00:12 | 2026-11-30 00:13 | short | expiré sans entrée |  |  |  | n.d. |  | – | D-S | contrat Kraken |
| P019 | 2026-11-26T06:39 | 2026-11-26 06:44 | short | clos | 2026-11-27 04:00 à 57 951 € (61 341 $) | 2026-11-29 20:00 | objectif 1 puis durée | +0,91 R | 2,29 € | oui | D-S | contrat Kraken |
| P018 | 2026-11-25T17:23 | 2026-11-25 17:24 | short | clos | 2026-11-25 18:00 à 56 306 € (59 600 $) | 2026-11-26 00:00 | stop | -1,00 R | -2,50 € | oui | D-S | contrat Kraken |
| P017 | 2026-11-24T10:16 | 2026-11-24 10:16 | short | expiré sans entrée |  |  |  | n.d. |  | – | D-S | contrat Kraken |
| P016 | 2026-11-23T15:20 | 2026-11-23 15:21 | short | expiré sans entrée |  |  |  | n.d. |  | – | D-S | contrat Kraken |
| P015 | 2026-11-21T16:49 | 2026-11-21 17:27 | short | clos | 2026-11-22 12:00 à 57 606 € (60 976 $) | 2026-11-23 13:00 | stop | -1,00 R | -2,50 € | oui | D-S | contrat Kraken |
| P014 | 2026-11-21T06:50 | 2026-11-21 06:51 | short | expiré sans entrée |  |  |  | n.d. |  | – | C-S | contrat Kraken |
| P013 | 2026-11-21T06:50 | 2026-11-21 06:51 | short | annulé : entrée trop éloignée du prix prévu |  |  |  | n.d. |  | – | D-S | contrat Kraken |
| P011 | 2026-11-19T15:08 | 2026-11-19 15:09 | short | expiré sans entrée |  |  |  | n.d. |  | – | D-S | contrat Kraken |
| P010 | 2026-11-18T14:51 | 2026-11-18 18:49 | short | annulé avant entrée |  |  |  | n.d. |  | – | D-S | contrat Kraken |
| P009 | 2026-11-18T14:51 | 2026-11-18 14:52 | short | annulé avant entrée |  |  |  | n.d. |  | – | D-S | contrat Kraken |
| P008 | 2026-11-15T00:08 | 2026-11-15 00:50 | short | expiré sans entrée |  |  |  | n.d. |  | – | C-S | Coinbase |
| P007 | 2026-11-15T00:08 | 2026-11-15 00:50 | short | clos | 2026-11-15 04:00 à 61 203 € (64 783 $) | 2026-11-17 12:00 | durée | -0,16 R | -0,40 € | oui | D-S | Coinbase |
| P006 | 2026-11-14T19:20 | 2026-11-15 00:44 | short | expiré sans entrée |  |  |  | n.d. |  | – | – | Coinbase |
| P005 | 2026-11-14T16:53 | 2026-11-15 00:44 | short | expiré sans entrée |  |  |  | n.d. |  | – | – | Coinbase |
| P004 | 2026-11-14T16:53 | 2026-11-15 00:44 | short | expiré sans entrée |  |  |  | n.d. |  | – | – | Coinbase |
| P003 | 2026-11-14T14:25 | 2026-11-15 00:44 | short | expiré sans entrée |  |  |  | n.d. |  | – | – | Coinbase |
| P002 | 2026-11-13T18:00 | 2026-11-15 00:44 | long | expiré sans entrée |  |  |  | n.d. |  | – | – | Coinbase |
| P001 | 2026-11-13T11:15 | 2026-11-15 00:44 | long | clos | 2026-11-13 15:00 à 64 714 € (68 500 $) | 2026-11-14 14:00 | stop | -1,00 R | -2,50 € | non (enregistré après l'entrée) | – | Coinbase |

## Détail des plans des règles
| Plan | Créé (UTC) | Enregistré (UTC) | Sens | État | Entrée | Sortie | Motif | Résultat | En euros | Configuration | Bougies |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S4-2026-12-04 | 2026-12-05T00:00 | 2026-12-05 00:28 | short | clos | 2026-12-05 00:00 à 42 899 € (45 409 $) | 2026-12-05 10:00 | objectif | +1,52 R | 3,81 € | S4 | contrat Kraken |
| S4-2026-12-03 | 2026-12-04T00:00 | 2026-12-04 00:42 | short | clos | 2026-12-04 00:00 à 49 856 € (52 773 $) | 2026-12-04 18:00 | objectif | +1,52 R | 3,81 € | S4 | contrat Kraken |
| S4-2026-12-02 | 2026-12-03T00:00 | 2026-12-03 04:23 | short | clos | 2026-12-03 00:00 à 55 609 € (58 862 $) | 2026-12-03 09:00 | objectif | +1,52 R | 3,81 € | S4 | contrat Kraken |
| S4-2026-11-15 | 2026-11-16T00:00 | 2026-11-16 06:16 | short | clos | 2026-11-16 00:00 à 61 704 € (65 314 $) | 2026-11-20 15:00 | objectif | +1,52 R | 3,81 € | S4 | contrat Kraken |

Un plan « ouvert » affiche son résultat provisoire à la dernière clôture. Résultats hors financement quand celui de Kraken n'est pas encore publié pour la période.
