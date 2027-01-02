# Backtest BTC, version 2 (02/01/2027 06:24 UTC)

Identifiant de reproduction : `342ae7e3f92a` (code 2e88254, Python 3.12.16, pandas 3.1.1, 128 fichiers de données, graine 0) ; détail dans `rapport/manifeste_backtest.json`.

## En bref
**AUCUNE STRATÉGIE N'A DÉMONTRÉ D'AVANTAGE EXPLOITABLE.** Test global sur 220 règles, filtres de régime compris : la meilleure ne bat pas le hasard des tests multiples (SPA de Hansen, p = 0,97).

- 31 règles ou configurations testées, dont 26 avec assez de trades pour conclure (au moins 30 trades et 10 épisodes).
- **Aucune configuration n'a d'avantage statistique démontré après frais.**
- 3 nettement perdante(s) : L5 Long après une purge, sous la moyenne 200 jours ; B-S-mm200 Short sur rejet sous la moyenne 200 jours ; D-L Long sur retour au-dessus d'une résistance cassée.
- Avec 26 tests, le hasard seul ferait ressortir environ 0,7 faux « positif ». Un résultat isolé ne prouve rien.
- Sélection annuelle sur le passé (règle choisie chaque 1er janvier, puis suivie ; pseudo hors échantillon, voir sa section) : 80 trades, -0,11 R par trade, intervalle -0,29 R à +0,11 R.
- Biais mécanique (cinq familles sur sept) et variation du prix à 7 jours : aucun lien mesurable (corrélation de rang 0,06, intervalle -0,02 à 0,13).
- Le biais complet de la méthode (avec les flux des ETF et les événements) ne peut pas être rejoué sur le passé : seul le mode papier (`rapport/papier.md`) peut le juger.

## Comment lire
- Données : bougies de 4 heures du 2017-01-01 au 2027-01-02 (21 914 bougies).
- 1 R = la perte prévue quand le stop saute, frais (0,05 % par ordre) et glissement (0,10 % au stop) compris. −0,10 R par trade : on perd 10 % de la mise risquée à chaque trade.
- Épisodes : les trades séparés de moins de 10 jours comptent comme un seul épisode de marché (30 jours au plus par épisode). L'intervalle à 95 % est calculé en tirant au sort des épisodes entiers (bootstrap par blocs).
- Référence : le même plan, avec des entrées toutes les 20 heures sans aucun signal. Une règle doit faire mieux pour avoir un intérêt.
- Avec financement réel : résultat sur les seuls trades dont le financement est connu (Kraken depuis un an, Deribit depuis 2019), comparé au même échantillon sans financement. Aucun financement n'est supposé quand il manque.
- Moitiés : avant et après le 2022-01-01. Coûts dégradés : frais doublés, glissement triplé.
- Hypothèses d'exécution (`simulation.HYPOTHESES`, modifiables par variable d'environnement) : glissement des ordres au marché sans stop (entrée à l'ouverture, sortie en fin de durée) 0,00 % (optimiste : spread non collecté) ; ordre limite : exécuté dès que le prix touche le niveau (optimiste) ; rempli en cours de bougie : objectifs de cette bougie ignorés, stop compté (le prix a forcément franchi le niveau avant un stop situé au-delà) ; rempli à l'ouverture (ouverture déjà meilleure que le niveau) : bougie entière, comme une entrée au marché ; stop et objectif dans la même bougie : stop compté.
- Données externes : chaque décision n'utilise que ce qui était publié à la clôture (0 h UTC). On-chain (Coin Metrics) et macro : valeur de la veille, leur publication arrivant après minuit (mesuré sur l'historique du dépôt). Fear & Greed, financement et prix : valeur du jour. Depuis cette correction (28 nov. 2026), S4 et L7 ne profitent plus d'une information que l'on n'aurait pas eue.
- Verdicts : « candidat » exige un intervalle entièrement positif, deux moitiés positives, mieux que la référence et un résultat encore positif avec des coûts dégradés.

## Règles journalières
Stop 4 %, objectif 6,5 %, 7 jours au plus, sortie unique.

| Règle | Trades | Épisodes | Gagnants | R moyen | Intervalle à 95 % | Référence | Avec financement réel | 1re moitié | 2e moitié | Coûts dégradés | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L0 Référence : long chaque lundi | 521 | 105 | 41 % | +0,00 R | -0,09 R à +0,10 R | +0,01 R | -0,05 R sur 399 (contre -0,04 R sans) | +0,03 R | -0,02 R | -0,04 R | pas d'avantage démontré |
| L1 Long en peur extrême (Fear & Greed ≤ 20) | 246 | 43 | 35 % | -0,13 R | -0,29 R à +0,03 R | +0,01 R | -0,15 R sur 195 (contre -0,15 R sans) | -0,06 R | -0,20 R | -0,19 R | pas d'avantage démontré |
| L2 Long en peur extrême, sous la moyenne 200 jours | 227 | 40 | 37 % | -0,11 R | -0,27 R à +0,08 R | +0,01 R | -0,12 R sur 177 (contre -0,12 R sans) | +0,01 R | -0,20 R | -0,16 R | pas d'avantage démontré |
| L3 Long en peur extrême, au-dessus de la moyenne 200 jours | 19 | 7 | 21 % | -0,47 R | -0,86 R à -0,19 R | +0,01 R | -0,44 R sur 18 (contre -0,44 R sans) | -0,53 R | -0,16 R | -0,53 R | échantillon insuffisant |
| L4 Long après une purge (−10 % en 7 jours) | 238 | 66 | 34 % | -0,17 R | -0,30 R à +0,00 R | +0,01 R | -0,15 R sur 142 (contre -0,15 R sans) | -0,16 R | -0,19 R | -0,22 R | pas d'avantage démontré |
| L5 Long après une purge, sous la moyenne 200 jours | 138 | 40 | 32 % | -0,20 R | -0,38 R à -0,02 R | +0,01 R | -0,19 R sur 93 (contre -0,20 R sans) | -0,16 R | -0,26 R | -0,26 R | négatif |
| L6 Long quand le financement est négatif (3 jours) | 278 | 66 | 42 % | +0,02 R | -0,12 R à +0,16 R | +0,01 R | +0,02 R sur 278 (contre +0,02 R sans) | +0,06 R | -0,01 R | -0,03 R | pas d'avantage démontré |
| L7 Long quand le biais mécanique est ≥ +5 | 80 | 34 | 56 % | +0,20 R | -0,05 R à +0,42 R | +0,01 R | +0,15 R sur 76 (contre +0,17 R sans) | +0,48 R | +0,10 R | +0,15 R | pas d'avantage démontré |
| S0 Référence : short chaque lundi | 522 | 105 | 42 % | -0,05 R | -0,14 R à +0,04 R | -0,07 R | -0,04 R sur 399 (contre -0,05 R sans) | -0,08 R | -0,02 R | -0,10 R | pas d'avantage démontré |
| S1 Short sur rebond (+8 % en 7 jours) sous la moyenne 200 jours | 78 | 35 | 36 % | -0,13 R | -0,32 R à +0,07 R | -0,07 R | -0,28 R sur 52 (contre -0,28 R sans) | -0,07 R | -0,25 R | -0,19 R | pas d'avantage démontré |
| S2 Short en avidité extrême (Fear & Greed ≥ 80) | 87 | 16 | 33 % | -0,14 R | -0,37 R à +0,20 R | -0,07 R | -0,11 R sur 86 (contre -0,14 R sans) | -0,17 R | -0,02 R | -0,19 R | pas d'avantage démontré |
| S3 Short chaque lundi sous la moyenne 200 jours | 222 | 53 | 42 % | -0,05 R | -0,18 R à +0,09 R | -0,07 R | -0,06 R sur 166 (contre -0,06 R sans) | +0,01 R | -0,09 R | -0,09 R | pas d'avantage démontré |
| S4 Short quand le biais mécanique est ≤ −5 | 47 | 20 | 51 % | +0,16 R | -0,26 R à +0,49 R | -0,07 R | +0,17 R sur 41 (contre +0,17 R sans) | -0,08 R | +0,23 R | +0,12 R | pas d'avantage démontré |

## Configurations de la méthode, en bougies de 4 heures
Entrée à l'ouverture de la bougie qui suit le signal. Stop derrière l'extrême des 3 dernières bougies (entre 1,5 % et 6 % ; au-delà, pas de trade). Moitié de la position sortie à 1,2 R, stop ramené à l'entrée, reste à 2,4 R, 5 jours au plus.

| Règle | Trades | Épisodes | Gagnants | R moyen | Intervalle à 95 % | Référence | Avec financement réel | 1re moitié | 2e moitié | Coûts dégradés | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A-L Long sur rejet d'un support (plus bas de 20 jours) | 117 | 55 | 42 % | -0,16 R | -0,34 R à +0,04 R | -0,03 R | -0,18 R sur 95 (contre -0,17 R sans) | -0,18 R | -0,15 R | -0,24 R | pas d'avantage démontré |
| A-L+ Long sur rejet d'un support (plus bas de 20 jours), dans le sens de la moyenne 200 jours | 49 | 27 | 45 % | -0,11 R | -0,40 R à +0,26 R | -0,03 R | -0,10 R sur 48 (contre -0,09 R sans) | -0,13 R | -0,10 R | -0,20 R | pas d'avantage démontré |
| A-S Short sur rejet d'une résistance (plus haut de 20 jours) | 208 | 81 | 45 % | -0,08 R | -0,22 R à +0,07 R | -0,09 R | -0,04 R sur 173 (contre -0,06 R sans) | -0,13 R | -0,04 R | -0,18 R | pas d'avantage démontré |
| A-S+ Short sur rejet d'une résistance (plus haut de 20 jours), dans le sens de la moyenne 200 jours | 59 | 30 | 37 % | -0,17 R | -0,39 R à +0,10 R | -0,09 R | -0,17 R sur 46 (contre -0,18 R sans) | -0,20 R | -0,16 R | -0,28 R | pas d'avantage démontré |
| B-L-mm50 Long sur rebond sur la moyenne 50 jours | 109 | 61 | 47 % | +0,01 R | -0,18 R à +0,21 R | -0,03 R | +0,09 R sur 83 (contre +0,10 R sans) | -0,15 R | +0,12 R | -0,08 R | pas d'avantage démontré |
| B-S-mm50 Short sur rejet sous la moyenne 50 jours | 107 | 61 | 47 % | -0,04 R | -0,25 R à +0,15 R | -0,09 R | -0,06 R sur 83 (contre -0,06 R sans) | -0,11 R | +0,01 R | -0,14 R | pas d'avantage démontré |
| B-L-mm200 Long sur rebond sur la moyenne 200 jours | 28 | 19 | 36 % | -0,24 R | -0,56 R à +0,16 R | -0,03 R | -0,29 R sur 26 (contre -0,28 R sans) | -0,47 R | +0,03 R | -0,33 R | échantillon insuffisant |
| B-S-mm200 Short sur rejet sous la moyenne 200 jours | 35 | 15 | 43 % | -0,27 R | -0,49 R à -0,05 R | -0,09 R | -0,26 R sur 35 (contre -0,27 R sans) | -0,38 R | -0,16 R | -0,38 R | négatif |
| B-L-mm200s Long sur rebond sur la moyenne 200 semaines | 29 | 11 | 52 % | +0,17 R | -0,02 R à +0,36 R | -0,05 R | +0,16 R sur 29 (contre +0,17 R sans) | n.d. | +0,17 R | +0,08 R | échantillon insuffisant |
| B-S-mm200s Short sur rejet sous la moyenne 200 semaines | 24 | 8 | 21 % | -0,48 R | -0,83 R à +0,02 R | -0,09 R | -0,48 R sur 24 (contre -0,48 R sans) | n.d. | -0,48 R | -0,60 R | échantillon insuffisant |
| C-S Short sur cassure d'un support en clôture journalière | 67 | 51 | 40 % | -0,11 R | -0,39 R à +0,15 R | -0,05 R | -0,12 R sur 52 (contre -0,12 R sans) | -0,28 R | -0,01 R | -0,18 R | pas d'avantage démontré |
| C-S+ Short sur cassure d'un support en clôture journalière, dans le sens de la moyenne 200 jours | 44 | 33 | 48 % | +0,01 R | -0,32 R à +0,30 R | -0,05 R | +0,14 R sur 31 (contre +0,14 R sans) | -0,32 R | +0,26 R | -0,06 R | pas d'avantage démontré |
| D-S Short sur rebond raté (retour sous un support cassé) | 45 | 40 | 42 % | -0,11 R | -0,43 R à +0,21 R | -0,09 R | -0,11 R sur 34 (contre -0,11 R sans) | -0,20 R | -0,06 R | -0,21 R | pas d'avantage démontré |
| D-S+ Short sur rebond raté (retour sous un support cassé), dans le sens de la moyenne 200 jours | 29 | 26 | 45 % | -0,04 R | -0,47 R à +0,36 R | -0,09 R | +0,04 R sur 20 (contre +0,04 R sans) | -0,27 R | +0,14 R | -0,13 R | échantillon insuffisant |
| C-L Long sur cassure d'une résistance en clôture journalière | 131 | 74 | 48 % | +0,10 R | -0,11 R à +0,31 R | -0,03 R | +0,00 R sur 101 (contre +0,03 R sans) | +0,15 R | +0,03 R | +0,02 R | pas d'avantage démontré |
| C-L+ Long sur cassure d'une résistance en clôture journalière, dans le sens de la moyenne 200 jours | 83 | 47 | 45 % | +0,04 R | -0,24 R à +0,31 R | -0,03 R | +0,00 R sur 75 (contre +0,04 R sans) | -0,01 R | +0,09 R | -0,04 R | pas d'avantage démontré |
| D-L Long sur retour au-dessus d'une résistance cassée | 97 | 66 | 40 % | -0,21 R | -0,40 R à -0,00 R | -0,03 R | -0,32 R sur 79 (contre -0,30 R sans) | -0,05 R | -0,38 R | -0,30 R | négatif |
| D-L+ Long sur retour au-dessus d'une résistance cassée, dans le sens de la moyenne 200 jours | 63 | 40 | 41 % | -0,24 R | -0,48 R à +0,00 R | -0,03 R | -0,29 R sur 56 (contre -0,27 R sans) | -0,22 R | -0,27 R | -0,33 R | pas d'avantage démontré |

Définitions : support et résistance = plus bas et plus haut des 20 derniers jours ; « rejet » = la bougie touche le niveau (à 0,3 % près) puis clôture du bon côté ; « cassure » = clôture journalière au-delà du niveau ; « rebond raté » = dans les 7 jours après une cassure, retour au contact du niveau puis clôture du mauvais côté.

## Sensibilité à la largeur du stop (configurations 4 heures)
Mêmes signaux et mêmes objectifs en R (1,2 R et 2,4 R) ; seul le stop change : k fois l'ATR des bougies de 4 heures (14 bougies) connu à la clôture du signal, sans bornes. « Actuel » : stop de structure, avec sa largeur médiane en ATR. Chaque case : R moyen (trades) ; en dessous, avec coûts dégradés. Plateau : au moins 3 largeurs voisines encore positives avec coûts dégradés.

| Configuration | Actuel | 0,50 ATR | 0,75 ATR | 1,00 ATR | 1,25 ATR | 1,50 ATR | 2,00 ATR | 3,00 ATR | Plateau |
|---|---|---|---|---|---|---|---|---|---|
| A-L Long sur rejet d'un support (plus bas de 20 jours) | -0,16 R (117)<br>-0,24 R<br>médiane 1,44 ATR | -0,10 R (159)<br>-0,31 R | -0,12 R (154)<br>-0,27 R | -0,06 R (143)<br>-0,18 R | -0,02 R (135)<br>-0,11 R | +0,04 R (127)<br>-0,03 R | +0,03 R (113)<br>-0,02 R | -0,02 R (105)<br>-0,05 R | non |
| A-S Short sur rejet d'une résistance (plus haut de 20 jours) | -0,08 R (208)<br>-0,18 R<br>médiane 1,34 ATR | -0,16 R (264)<br>-0,40 R | -0,13 R (248)<br>-0,31 R | -0,10 R (234)<br>-0,24 R | -0,10 R (216)<br>-0,21 R | -0,11 R (203)<br>-0,20 R | -0,08 R (177)<br>-0,15 R | -0,03 R (162)<br>-0,07 R | non |
| B-L-mm50 Long sur rebond sur la moyenne 50 jours | +0,01 R (109)<br>-0,08 R<br>médiane 1,51 ATR | -0,14 R (189)<br>-0,40 R | -0,02 R (163)<br>-0,21 R | -0,03 R (137)<br>-0,17 R | -0,01 R (123)<br>-0,12 R | +0,03 R (111)<br>-0,06 R | +0,07 R (101)<br>+0,01 R | +0,08 R (93)<br>+0,04 R | non |
| B-S-mm50 Short sur rejet sous la moyenne 50 jours | -0,04 R (107)<br>-0,14 R<br>médiane 1,54 ATR | -0,13 R (158)<br>-0,39 R | -0,00 R (138)<br>-0,19 R | -0,03 R (128)<br>-0,19 R | -0,02 R (109)<br>-0,15 R | +0,07 R (102)<br>-0,03 R | +0,05 R (93)<br>-0,02 R | +0,01 R (86)<br>-0,04 R | non |
| B-L-mm200 Long sur rebond sur la moyenne 200 jours | -0,24 R (28)<br>-0,33 R<br>médiane 1,25 ATR | -0,34 R (50)<br>-0,55 R | -0,29 R (43)<br>-0,44 R | -0,17 R (39)<br>-0,28 R | -0,26 R (36)<br>-0,35 R | -0,28 R (33)<br>-0,36 R | -0,20 R (30)<br>-0,26 R | -0,03 R (28)<br>-0,06 R | non |
| B-S-mm200 Short sur rejet sous la moyenne 200 jours | -0,27 R (35)<br>-0,38 R<br>médiane 1,11 ATR | -0,20 R (64)<br>-0,42 R | -0,12 R (53)<br>-0,28 R | -0,21 R (43)<br>-0,34 R | -0,19 R (37)<br>-0,29 R | -0,10 R (34)<br>-0,18 R | -0,20 R (31)<br>-0,27 R | -0,23 R (27)<br>-0,27 R | non |
| B-L-mm200s Long sur rebond sur la moyenne 200 semaines | +0,17 R (29)<br>+0,08 R<br>médiane 1,33 ATR | -0,25 R (54)<br>-0,52 R | -0,17 R (45)<br>-0,36 R | -0,06 R (37)<br>-0,21 R | +0,04 R (32)<br>-0,08 R | +0,14 R (29)<br>+0,04 R | +0,08 R (24)<br>+0,00 R | +0,10 R (23)<br>+0,05 R | non |
| B-S-mm200s Short sur rejet sous la moyenne 200 semaines | -0,48 R (24)<br>-0,60 R<br>médiane 1,48 ATR | -0,46 R (36)<br>-0,75 R | -0,51 R (34)<br>-0,72 R | -0,51 R (30)<br>-0,68 R | -0,23 R (23)<br>-0,36 R | -0,45 R (23)<br>-0,56 R | -0,45 R (19)<br>-0,53 R | -0,61 R (14)<br>-0,66 R | non |
| C-S Short sur cassure d'un support en clôture journalière | -0,11 R (67)<br>-0,18 R<br>médiane 1,80 ATR | +0,08 R (95)<br>-0,11 R | +0,05 R (95)<br>-0,08 R | +0,01 R (95)<br>-0,09 R | +0,12 R (91)<br>+0,03 R | +0,07 R (89)<br>-0,01 R | +0,05 R (88)<br>-0,01 R | -0,03 R (84)<br>-0,06 R | non |
| D-S Short sur rebond raté (retour sous un support cassé) | -0,11 R (45)<br>-0,21 R<br>médiane 1,15 ATR | -0,07 R (55)<br>-0,27 R | -0,02 R (55)<br>-0,16 R | +0,10 R (55)<br>-0,01 R | +0,12 R (55)<br>+0,04 R | +0,07 R (55)<br>-0,01 R | -0,12 R (54)<br>-0,18 R | -0,06 R (54)<br>-0,10 R | non |
| C-L Long sur cassure d'une résistance en clôture journalière | +0,10 R (131)<br>+0,02 R<br>médiane 1,89 ATR | -0,06 R (173)<br>-0,29 R | +0,12 R (171)<br>-0,04 R | +0,09 R (169)<br>-0,03 R | +0,13 R (166)<br>+0,02 R | +0,14 R (158)<br>+0,06 R | +0,16 R (151)<br>+0,10 R | +0,16 R (145)<br>+0,12 R | oui |
| D-L Long sur retour au-dessus d'une résistance cassée | -0,21 R (97)<br>-0,30 R<br>médiane 1,44 ATR | -0,21 R (123)<br>-0,44 R | -0,29 R (122)<br>-0,47 R | -0,25 R (121)<br>-0,38 R | -0,20 R (121)<br>-0,31 R | -0,22 R (116)<br>-0,31 R | -0,16 R (112)<br>-0,22 R | -0,04 R (107)<br>-0,08 R | non |

- Configurations avec un plateau : C-L. Une case ne compte qu'avec au moins 30 trades.
- 84 cases testées : quelques cases positives par hasard sont attendues. Une case isolée ne prouve rien, et retenir la meilleure largeur serait de l'optimisation sur le passé. Un plateau désigne au mieux un candidat à confirmer en mode papier.

## Résultats par régime de marché
Régime connu à la clôture du signal : tendance (clôture de la veille au-dessus ou au-dessous de la moyenne 200 jours) et volatilité (ATR de 4 h au-dessus ou au-dessous de sa médiane des 180 jours précédents). Définitions fixées à l'avance. Part du temps passé dans chaque régime : haussier calme 26 % ; haussier agité 29 % ; baissier calme 27 % ; baissier agité 18 %.

Chaque case : R moyen par trade (trades). ✓ : au moins 30 trades et intervalle à 95 % (tirage par épisodes) entièrement positif. Comparer chaque case à la référence du même régime : en tendance haussière, un long gagne souvent sans aucun signal.

| Règle | haussier calme | haussier agité | baissier calme | baissier agité |
|---|---|---|---|---|
| *Référence long (entrées toutes les 20 h, stop 3 %)* | -0,02 R (1102) | +0,00 R (1182) | -0,00 R (1107) | -0,04 R (746) |
| *Référence short (entrées toutes les 20 h, stop 3 %)* | -0,02 R (1102) | -0,10 R (1182) | -0,02 R (1107) | -0,06 R (746) |
| L0 Référence : long chaque lundi | -0,07 R (186) | +0,20 R (84) | -0,05 R (173) | -0,09 R (49) |
| L1 Long en peur extrême (Fear & Greed ≤ 20) | +1,52 R (1) | -0,62 R (20) | +0,04 R (50) | -0,14 R (175) |
| L2 Long en peur extrême, sous la moyenne 200 jours | aucun trade | -1,00 R (3) | +0,04 R (50) | -0,13 R (174) |
| L3 Long en peur extrême, au-dessus de la moyenne 200 jours | +1,52 R (1) | -0,55 R (17) | aucun trade | -1,00 R (1) |
| L4 Long après une purge (−10 % en 7 jours) | +0,68 R (3) | -0,17 R (88) | -0,06 R (24) | -0,25 R (106) |
| L5 Long après une purge, sous la moyenne 200 jours | +1,52 R (1) | -0,47 R (9) | -0,06 R (24) | -0,23 R (104) |
| L6 Long quand le financement est négatif (3 jours) | +0,32 R (26) | +0,01 R (65) | +0,10 R (67) | -0,09 R (120) |
| L7 Long quand le biais mécanique est ≥ +5 | +0,03 R (27) | +0,26 R (42) | +0,06 R (7) | +0,89 R (4) |
| S0 Référence : short chaque lundi | +0,07 R (187) | -0,28 R (84) | -0,04 R (173) | -0,02 R (49) |
| S1 Short sur rebond (+8 % en 7 jours) sous la moyenne 200 jours | -1,00 R (1) | aucun trade | -0,02 R (34) | -0,20 R (43) |
| S2 Short en avidité extrême (Fear & Greed ≥ 80) | +0,58 R (7) | -0,20 R (80) | aucun trade | aucun trade |
| S3 Short chaque lundi sous la moyenne 200 jours | -1,00 R (1) | -0,16 R (3) | -0,04 R (170) | -0,05 R (48) |
| S4 Short quand le biais mécanique est ≤ −5 | aucun trade | -0,52 R (5) | +0,38 R (13) | +0,19 R (29) |
| A-L Long sur rejet d'un support (plus bas de 20 jours) | +0,04 R (21) | -0,22 R (28) | +0,04 R (32) | -0,36 R (34) |
| A-L+ Long sur rejet d'un support (plus bas de 20 jours), dans le sens de la moyenne 200 jours | +0,04 R (21) | -0,22 R (28) | aucun trade | aucun trade |
| A-S Short sur rejet d'une résistance (plus haut de 20 jours) | -0,05 R (60) | -0,02 R (80) | -0,25 R (36) | -0,03 R (24) |
| A-S+ Short sur rejet d'une résistance (plus haut de 20 jours), dans le sens de la moyenne 200 jours | aucun trade | aucun trade | -0,27 R (35) | -0,03 R (24) |
| B-L-mm50 Long sur rebond sur la moyenne 50 jours | +0,01 R (24) | -0,06 R (35) | -0,09 R (34) | +0,39 R (11) |
| B-S-mm50 Short sur rejet sous la moyenne 50 jours | -0,01 R (29) | +0,13 R (24) | -0,20 R (35) | -0,13 R (16) |
| B-L-mm200 Long sur rebond sur la moyenne 200 jours | -0,67 R (8) | -0,07 R (20) | aucun trade | aucun trade |
| B-S-mm200 Short sur rejet sous la moyenne 200 jours | aucun trade | aucun trade | -0,31 R (20) | -0,22 R (15) |
| B-L-mm200s Long sur rebond sur la moyenne 200 semaines | +0,71 R (3) | +0,16 R (4) | +0,27 R (13) | -0,16 R (9) |
| B-S-mm200s Short sur rejet sous la moyenne 200 semaines | +0,52 R (1) | +0,05 R (5) | -0,62 R (8) | -0,74 R (10) |
| C-S Short sur cassure d'un support en clôture journalière | +0,23 R (7) | -0,51 R (20) | -0,38 R (22) | +0,47 R (17) |
| C-S+ Short sur cassure d'un support en clôture journalière, dans le sens de la moyenne 200 jours | aucun trade | +0,15 R (5) | -0,38 R (22) | +0,47 R (17) |
| D-S Short sur rebond raté (retour sous un support cassé) | -0,58 R (9) | +0,19 R (7) | -0,21 R (13) | +0,09 R (16) |
| D-S+ Short sur rebond raté (retour sous un support cassé), dans le sens de la moyenne 200 jours | aucun trade | aucun trade | -0,21 R (13) | +0,09 R (16) |
| C-L Long sur cassure d'une résistance en clôture journalière | +0,10 R (38) | +0,09 R (40) | -0,01 R (26) | -0,16 R (12) |
| C-L+ Long sur cassure d'une résistance en clôture journalière, dans le sens de la moyenne 200 jours | +0,10 R (38) | +0,09 R (40) | -1,00 R (2) | -0,74 R (3) |
| D-L Long sur retour au-dessus d'une résistance cassée | -0,26 R (26) | -0,23 R (37) | -0,07 R (16) | -0,56 R (11) |
| D-L+ Long sur retour au-dessus d'une résistance cassée, dans le sens de la moyenne 200 jours | -0,26 R (26) | -0,23 R (37) | aucun trade | aucun trade |

- 0 case(s) ✓ sur 124. Avec autant de cases, quelques-unes sortent par hasard : le test global ci-dessous inclut chaque règle filtrée par régime, et c'est lui qui tranche.
- Un régime où une règle perd nettement est une condition où il vaut mieux ne pas la suivre.

## Test global : la meilleure règle bat-elle le hasard des tests multiples ?
Toutes les règles et configurations de ce rapport, grille de sensibilité du stop comprise : 115 séries ayant au moins un trade, sur 3654 jours. Chaque série = R des trades clos chaque jour, 0 sans trade ; la référence est « ne rien faire ». Tirages : bootstrap stationnaire, blocs de 20 jours en moyenne, 1000 tirages communs à toutes les règles.

| Coûts | Meilleure règle (t de Student) | Ses trades | R moyen par trade | Reality Check de White | SPA de Hansen |
|---|---|---|---|---|---|
| normaux | C-L Long sur cassure d'une résistance en clôture journalière, stop à 2,00 ATR (1,85) | 151 | +0,16 R | p = 0,778 | p = 0,803 |
| dégradés | C-L Long sur cassure d'une résistance en clôture journalière, stop à 3,00 ATR (1,34) | 145 | +0,12 R | p = 0,975 | p = 0,969 |
| normaux, avec filtres de régime (220 séries) | C-L Long sur cassure d'une résistance en clôture journalière, stop à 2,00 ATR (1,85) | 151 | +0,16 R | p = 0,811 | p = 0,967 |
| dégradés, avec filtres de régime | C-L Long sur cassure d'une résistance en clôture journalière, stop à 3,00 ATR (1,34) | 145 | +0,12 R | p = 0,987 | p = 1,000 |

Lecture : p est la probabilité que le hasard seul, avec autant de règles, produise une meilleure règle au moins aussi bonne. Sous 0,05, la meilleure règle dépasse le hasard des tests multiples (ce n'est pas encore une validation : elle reste à confirmer en papier). Au-dessus, son résultat s'explique par le nombre de règles essayées. Le SPA, plus précis quand beaucoup de règles sont nettement perdantes, fait foi.

## Classement des stratégies
Statuts, du plus sévère au plus favorable : abandonnée (intervalle du backtest entièrement négatif), dégradée (en papier, au moins 30 trades clos et intervalle entièrement négatif), exploratoire, prometteuse (candidat ou positif mais fragile au backtest, ou plateau de sensibilité au stop), en papier, significative au backtest (candidat et meilleure au test global avec SPA p < 0,05 : encore dans l'échantillon), validée hors échantillon (en papier : au moins 30 trades clos, 10 épisodes et intervalle entièrement positif, critère de `JOURNAL.md`). Seuils fixés à l'avance.

| Stratégie | Verdict du backtest | Plateau | Papier (clos comptés) | Statut |
|---|---|---|---|---|
| L0 Référence : long chaque lundi | pas d'avantage démontré |  |  | exploratoire |
| L1 Long en peur extrême (Fear & Greed ≤ 20) | pas d'avantage démontré |  |  | exploratoire |
| L2 Long en peur extrême, sous la moyenne 200 jours | pas d'avantage démontré |  |  | exploratoire |
| L3 Long en peur extrême, au-dessus de la moyenne 200 jours | échantillon insuffisant |  |  | exploratoire |
| L4 Long après une purge (−10 % en 7 jours) | pas d'avantage démontré |  |  | exploratoire |
| L5 Long après une purge, sous la moyenne 200 jours | négatif |  |  | abandonnée |
| L6 Long quand le financement est négatif (3 jours) | pas d'avantage démontré |  |  | exploratoire |
| L7 Long quand le biais mécanique est ≥ +5 | pas d'avantage démontré |  | aucun clos, 0 ouvert(s) | en papier |
| S0 Référence : short chaque lundi | pas d'avantage démontré |  |  | exploratoire |
| S1 Short sur rebond (+8 % en 7 jours) sous la moyenne 200 jours | pas d'avantage démontré |  |  | exploratoire |
| S2 Short en avidité extrême (Fear & Greed ≥ 80) | pas d'avantage démontré |  |  | exploratoire |
| S3 Short chaque lundi sous la moyenne 200 jours | pas d'avantage démontré |  |  | exploratoire |
| S4 Short quand le biais mécanique est ≤ −5 | pas d'avantage démontré |  | 4 clos, +1,52 R, 0 ouvert(s) | en papier |
| A-L Long sur rejet d'un support (plus bas de 20 jours) | pas d'avantage démontré |  |  | exploratoire |
| A-L+ Long sur rejet d'un support (plus bas de 20 jours), dans le sens de la moyenne 200 jours | pas d'avantage démontré |  |  | exploratoire |
| A-S Short sur rejet d'une résistance (plus haut de 20 jours) | pas d'avantage démontré |  |  | exploratoire |
| A-S+ Short sur rejet d'une résistance (plus haut de 20 jours), dans le sens de la moyenne 200 jours | pas d'avantage démontré |  |  | exploratoire |
| B-L-mm50 Long sur rebond sur la moyenne 50 jours | pas d'avantage démontré |  |  | exploratoire |
| B-S-mm50 Short sur rejet sous la moyenne 50 jours | pas d'avantage démontré |  |  | exploratoire |
| B-L-mm200 Long sur rebond sur la moyenne 200 jours | échantillon insuffisant |  |  | exploratoire |
| B-S-mm200 Short sur rejet sous la moyenne 200 jours | négatif |  |  | abandonnée |
| B-L-mm200s Long sur rebond sur la moyenne 200 semaines | échantillon insuffisant |  |  | exploratoire |
| B-S-mm200s Short sur rejet sous la moyenne 200 semaines | échantillon insuffisant |  |  | exploratoire |
| C-S Short sur cassure d'un support en clôture journalière | pas d'avantage démontré |  |  | exploratoire |
| C-S+ Short sur cassure d'un support en clôture journalière, dans le sens de la moyenne 200 jours | pas d'avantage démontré |  |  | exploratoire |
| D-S Short sur rebond raté (retour sous un support cassé) | pas d'avantage démontré |  | 6 clos, -0,26 R, 0 ouvert(s) | en papier |
| D-S+ Short sur rebond raté (retour sous un support cassé), dans le sens de la moyenne 200 jours | échantillon insuffisant |  |  | exploratoire |
| C-L Long sur cassure d'une résistance en clôture journalière | pas d'avantage démontré | oui | aucun clos, 0 ouvert(s) | en papier |
| C-L+ Long sur cassure d'une résistance en clôture journalière, dans le sens de la moyenne 200 jours | pas d'avantage démontré |  |  | exploratoire |
| D-L Long sur retour au-dessus d'une résistance cassée | négatif |  |  | abandonnée |
| D-L+ Long sur retour au-dessus d'une résistance cassée, dans le sens de la moyenne 200 jours | pas d'avantage démontré |  |  | exploratoire |

- abandonnée : 3 ; en papier : 4 ; exploratoire : 24.
- Périodes de conception (voir `JOURNAL.md`) : C-L a été retenue pour le papier le 28 nov. 2026 après inspection de tout l'historique, et S4 et L7 le 15 nov. 2026 : leur backtest est dans l'échantillon et ne les confirme pas. Seuls les trades papier postérieurs (C-L : depuis le 29 nov. 2026) peuvent le faire.
- **Aucune stratégie validée hors échantillon.** Les stratégies « en papier » sont suivies pour accumuler des trades, pas parce qu'elles ont fait leurs preuves.

## Gestion du risque : simulation en euros
Capital 500 € (dépôt Kraken). Plafonds de perte par trade décidés le 30 nov. 2026 selon la solidité de la lecture : 5 €, 10 € et 25 €, soit 1 %, 2 % et 5 % ; le suivi papier, lui, se lit en R. Risque fixe en part du capital courant, R du backtest nets de frais et de glissement. Simulations : 2000 historiques alternatifs, épisodes de marché entiers tirés au sort. « Ruine » : le capital passe un jour sous la moitié de son sommet (50,0 % de baisse). Taille de position = risque / distance au stop.

**L7 Long quand le biais mécanique est ≥ +5** : 80 trades (34 épisodes), du 2019-02-28 au 2026-04-25 ; +0,20 R par trade, intervalle -0,05 R à +0,42 R. Kelly : approximation m/E[R²] 16,4 %, maximum exact de E[log(1 + f·R)] 17,6 % du capital par trade ; sur la borne basse de l'intervalle : -3,8 % et 0,0 % (aucun niveau de risque n'est démontré profitable). Simulations : 34 épisodes entiers par historique, soit 63 à 99 trades (5 à 95 % des cas).

| Risque par trade | Capital final (historique) | Par an | Pire baisse | Plus longue baisse | Simulations : médiane | 5 % des cas sous | Baisse ≥ 20 % | Ruine | Position médiane (max) |
|---|---|---|---|---|---|---|---|---|---|
| 0,5 % (2 €) | 540 € | +1,1 % | 3,4 % | 982 j | 540 € | 498 € | 0,0 % | 0,0 % | 12,5 % (12,5 %) |
| 1 % (5 €) | 582 € | +2,1 % | 6,7 % | 982 j | 582 € | 494 € | 0,1 % | 0,0 % | 25,0 % (25,0 %) |
| 2 % (10 €) | 671 € | +4,2 % | 13,1 % | 982 j | 671 € | 485 € | 5,2 % | 0,0 % | 50,0 % (50,0 %) |
| 5 % (25 €) | 973 € | +9,8 % | 30,1 % | 982 j | 973 € | 439 € | 79,0 % | 2,1 % | 125,0 % (125,0 %) ⚠ levier |

**S4 Short quand le biais mécanique est ≤ −5** : 47 trades (20 épisodes), du 2018-02-08 au 2026-12-05 ; +0,16 R par trade, intervalle -0,26 R à +0,49 R. Kelly : approximation m/E[R²] 12,6 %, maximum exact de E[log(1 + f·R)] 13,4 % du capital par trade ; sur la borne basse de l'intervalle : -19,5 % et 0,0 % (aucun niveau de risque n'est démontré profitable). Simulations : 20 épisodes entiers par historique, soit 32 à 65 trades (5 à 95 % des cas).

| Risque par trade | Capital final (historique) | Par an | Pire baisse | Plus longue baisse | Simulations : médiane | 5 % des cas sous | Baisse ≥ 20 % | Ruine | Position médiane (max) |
|---|---|---|---|---|---|---|---|---|---|
| 0,5 % (2 €) | 519 € | +0,4 % | 2,9 % | 1196 j | 518 € | 483 € | 0,0 % | 0,0 % | 12,5 % (12,5 %) |
| 1 % (5 €) | 539 € | +0,8 % | 5,8 % | 1196 j | 536 € | 467 € | 0,1 % | 0,0 % | 25,0 % (25,0 %) |
| 2 % (10 €) | 577 € | +1,6 % | 11,5 % | 1196 j | 570 € | 434 € | 7,6 % | 0,0 % | 50,0 % (50,0 %) |
| 5 % (25 €) | 683 € | +3,6 % | 27,0 % | 1198 j | 667 € | 337 € | 72,5 % | 2,4 % | 125,0 % (125,0 %) ⚠ levier |

**D-S Short sur rebond raté (retour sous un support cassé)** : 45 trades (40 épisodes), du 2017-09-19 au 2026-11-20 ; -0,11 R par trade, intervalle -0,43 R à +0,21 R. Kelly : approximation m/E[R²] -9,3 %, maximum exact de E[log(1 + f·R)] 0,0 % du capital par trade ; sur la borne basse de l'intervalle : -35,2 % et 0,0 % (aucun niveau de risque n'est démontré profitable). Simulations : 40 épisodes entiers par historique, soit 42 à 48 trades (5 à 95 % des cas).

| Risque par trade | Capital final (historique) | Par an | Pire baisse | Plus longue baisse | Simulations : médiane | 5 % des cas sous | Baisse ≥ 20 % | Ruine | Position médiane (max) |
|---|---|---|---|---|---|---|---|---|---|
| 0,5 % (2 €) | 487 € | -0,3 % | 6,4 % | 3347 j | 487 € | 459 € | 0,0 % | 0,0 % | 23,6 % (33,3 %) |
| 1 % (5 €) | 474 € | -0,6 % | 12,4 % | 3347 j | 473 € | 421 € | 1,9 % | 0,0 % | 47,1 % (66,7 %) |
| 2 % (10 €) | 446 € | -1,2 % | 23,6 % | 3347 j | 444 € | 353 € | 44,9 % | 0,0 % | 94,2 % (133,3 %) ⚠ levier |
| 5 % (25 €) | 361 € | -3,5 % | 50,6 % | 3347 j | 357 € | 202 € | 97,7 % | 29,1 % | 235,5 % (333,3 %) ⚠ levier |

**C-L Long sur cassure d'une résistance en clôture journalière** : 131 trades (74 épisodes), du 2017-02-01 au 2026-07-23 ; +0,10 R par trade, intervalle -0,11 R à +0,31 R. Kelly : approximation m/E[R²] 7,3 %, maximum exact de E[log(1 + f·R)] 7,6 % du capital par trade ; sur la borne basse de l'intervalle : -8,6 % et 0,0 % (aucun niveau de risque n'est démontré profitable). Simulations : 74 épisodes entiers par historique, soit 115 à 148 trades (5 à 95 % des cas).

| Risque par trade | Capital final (historique) | Par an | Pire baisse | Plus longue baisse | Simulations : médiane | 5 % des cas sous | Baisse ≥ 20 % | Ruine | Position médiane (max) |
|---|---|---|---|---|---|---|---|---|---|
| 0,5 % (2 €) | 531 € | +0,6 % | 4,5 % | 1824 j | 530 € | 475 € | 0,0 % | 0,0 % | 19,5 % (32,9 %) |
| 1 % (5 €) | 562 € | +1,2 % | 8,9 % | 1824 j | 560 € | 449 € | 4,5 % | 0,0 % | 38,9 % (65,8 %) |
| 2 % (10 €) | 620 € | +2,3 % | 17,2 % | 1824 j | 617 € | 398 € | 48,9 % | 0,5 % | 77,9 % (131,5 %) ⚠ levier |
| 5 % (25 €) | 757 € | +4,5 % | 38,4 % | 1824 j | 747 € | 253 € | 99,4 % | 33,2 % | 194,6 % (328,9 %) ⚠ levier |

- Lecture : doubler le risque double les gains comme les pertes. Comme aucune espérance n'est démontrée supérieure à zéro (borne basse de Kelly négative), un risque plus élevé multiplie surtout l'incertitude : regarder le cas défavorable (5 %) et la probabilité de baisse, pas le capital médian. Tant qu'aucune stratégie n'a fait ses preuves hors échantillon, chaque cran de risque agrandit surtout la perte possible.
- ⚠ levier : la position dépasse le capital pour au moins un trade (stop très proche). Le levier ne change pas la perte au stop, fixée par la taille et la distance du stop ; il permet seulement une position plus grande que la marge.

## Sensibilité à la liquidité (configurations 4 heures)
| Sens | Entrées en semaine | Entrées le week-end |
|---|---|---|
| Long | -0,00 R sur 408 | -0,26 R sur 103 |
| Short | -0,06 R sur 385 | -0,31 R sur 101 |

## Le biais mécanique prédit-il la suite ?
Approximation du biais de la méthode sur cinq familles (structure, positionnement, blockchain, macro, actifs risqués), de −10 à +10, du 2018-02-01 au 2026-12-25. Variation moyenne d'un jour quelconque à 7 jours : +0,8 %.

| Biais | Jours | Épisodes | Variation à 7 jours | Médiane | Hausse | À 14 jours | Écart à la moyenne | Intervalle à 95 % de l'écart |
|---|---|---|---|---|---|---|---|---|
| ≤ −5 (baissier) | 104 | 21 | -2,5 % | -1,1 % | 35 % | -6,7 % | -3,2 % | -7,0 % à +0,6 % |
| −4 à −2 | 700 | 55 | -0,2 % | -0,2 % | 49 % | +0,0 % | -1,0 % | -2,3 % à +0,2 % |
| −1 à +1 (neutre) | 1216 | 75 | +1,2 % | +0,5 % | 53 % | +2,5 % | +0,4 % | -0,4 % à +1,3 % |
| +2 à +4 | 969 | 56 | +1,1 % | +0,3 % | 52 % | +2,2 % | +0,3 % | -0,5 % à +1,3 % |
| ≥ +5 (haussier) | 257 | 31 | +1,5 % | +0,8 % | 56 % | +2,4 % | +0,7 % | -0,5 % à +2,2 % |

Si l'intervalle de l'écart contient zéro, la classe ne se distingue pas d'un jour quelconque. Blocs de 30 jours pour le bootstrap.

## Sélection annuelle sur le passé (pseudo hors échantillon)
Chaque 1er janvier, à partir de la 4e année, la règle au meilleur R moyen sur ses trades déjà clos (au moins 30, R moyen positif) est suivie pendant l'année. Ce test évite de choisir la règle en regardant l'année jugée. **Ce n'est pas une validation indépendante** : il ne corrige pas les biais suivants.

| Biais | Corrigé ici ? | Ce qui le traite (en partie) |
|---|---|---|
| Choix des paramètres (stops, objectifs, durées, seuils du biais) | non : fixés en 2026 en voyant tout l'historique, jamais réestimés sur le passé | grille de sensibilité du stop ; papier |
| Conception des familles de règles | non : la liste des candidates a été imaginée en novembre 2026, avec la connaissance de 2017-2026 | papier seulement |
| Sélection de la meilleure règle chaque année | oui pour le choix entre candidates ; mais la procédure elle-même (critère, date, 3 ans de recul) a été choisie après coup, et ne fait que 7 choix | papier |
| Tests multiples sur les configurations | non | test global (SPA) : couvre les règles codées, la grille et les régimes, pas les idées écartées avant d'être codées ; sa p-valeur est donc plutôt trop favorable |

| Année suivie | Règle retenue au 1er janvier | R moyen sur le passé | Trades de l'année | R moyen de l'année |
|---|---|---|---|---|
| 2020 | C-L Long sur cassure d'une résistance en clôture journalière | +0,40 R | 24 | +0,07 R |
| 2021 | C-L Long sur cassure d'une résistance en clôture journalière | +0,25 R | 14 | -0,37 R |
| 2022 | C-L Long sur cassure d'une résistance en clôture journalière | +0,15 R | 7 | -0,41 R |
| 2023 | S4 Short quand le biais mécanique est ≤ −5 | +0,12 R | 3 | -0,35 R |
| 2024 | L7 Long quand le biais mécanique est ≥ +5 | +0,33 R | 14 | -0,05 R |
| 2025 | L7 Long quand le biais mécanique est ≥ +5 | +0,26 R | 17 | -0,06 R |
| 2026 | L7 Long quand le biais mécanique est ≥ +5 | +0,19 R | 1 | +0,58 R |
| 2027 | L7 Long quand le biais mécanique est ≥ +5 | +0,20 R | 0 | n.d. |

## Robustesse des règles journalières
R moyen quand on change le stop et la durée (objectif = 1,6 fois le stop). Nombre de trades entre parenthèses.

**L2 Long en peur extrême, sous la moyenne 200 jours**

| Stop | 3 jours | 7 jours | 14 jours |
|---|---|---|---|
| 3 % | -0,10 R (311) | -0,11 R (282) | -0,12 R (280) |
| 4 % | -0,09 R (275) | -0,11 R (227) | -0,10 R (219) |
| 6 % | -0,04 R (236) | -0,04 R (167) | -0,03 R (149) |

**S1 Short sur rebond (+8 % en 7 jours) sous la moyenne 200 jours**

| Stop | 3 jours | 7 jours | 14 jours |
|---|---|---|---|
| 3 % | -0,09 R (104) | -0,10 R (96) | -0,12 R (96) |
| 4 % | -0,04 R (89) | -0,13 R (78) | -0,13 R (78) |
| 6 % | -0,01 R (82) | +0,04 R (63) | +0,04 R (63) |

## Suivi de tendance sans stop, sans levier
| Stratégie | Période | Rendement annuel | Pire baisse | Temps en position | Détenir sur la même période |
|---|---|---|---|---|---|
| Long au-dessus de la moyenne 200 jours, sans financement | 2017-07-19 au 2027-01-01 | +40,7 % | -70,7 % | 55 % | +37,9 % |
| Long au-dessus de la moyenne 200 jours, avec financement réel | 2019-05-02 au 2027-01-01 | +23,1 % | -65,5 % | 59 % | +32,7 % |
| Short sous la moyenne 200 jours, sans financement | 2017-07-19 au 2027-01-01 | -16,7 % | -92,1 % | 45 % | +37,9 % |
| Short sous la moyenne 200 jours, avec financement réel | 2019-05-02 au 2027-01-01 | -16,5 % | -87,3 % | 41 % | +32,7 % |

## Limites
- Les définitions mécaniques approchent les configurations de la méthode ; elles ne reproduisent pas le jugement d'une analyse (choix des niveaux, lecture des flux, actualité).
- Les flux des ETF, les liquidations et les événements ne sont pas testés, faute d'historique gratuit.
- Le financement réel avant 2025 est celui de Deribit, pas de Kraken.
- Dans une bougie de 4 heures, l'ordre entre stop et objectif reste inconnu : le stop est compté.
- L'historique couvre surtout des marchés haussiers : les règles « long » y sont flattées, les « short » pénalisées.
- Aucun réglage n'a été ajusté pour améliorer ces résultats.
## Contrôles de fuite d'information et de profondeur d'historique
Inspirés de Freqtrade (lookahead-analysis, recursive-analysis), portés sur ce moteur. Fuite : l'historique est coupé à plusieurs dates et tout est recalculé ; chaque valeur connue avant la coupure (indicateurs, biais, régime, ATR, signaux, trades clos) doit être identique. Profondeur : l'historique commence plus tard ; chaque valeur doit redevenir identique après l'initialisation. Ce qui ne se déclenche jamais n'est pas éprouvé, et un contrôle propre n'établit aucune rentabilité.

| Coupure | Valeurs comparées | Valeurs différentes | Trades clos comparés | Trades différents |
|---|---|---|---|---|
| 2025-02-01 | 316010 | 0 | 2923 | 0 |
| 2026-03-08 | 358796 | 0 | 3333 | 0 |
| 2026-11-03 | 384476 | 0 | 3586 | 0 |

- **Aucune fuite détectée** sur 37 séries.

Parité backtest / papier : chaque trade du backtest des règles suivies en papier est rejoué par le moteur du mode papier (`papier.evaluer`), sur les mêmes bougies, avec le plan que le robot inscrirait. Ne couvre pas l'écart de bougies (papier : perpétuel Kraken en 1 h ; backtest : Coinbase en 4 h).

| Règle | Trades rejoués | Différents | Exemples |
|---|---|---|---|
| S4 | 47 | 0 |  |
| L7 | 80 | 0 |  |
| C-L | 131 | 0 |  |

Initialisation, en jours après le début de l'historique, avant que la valeur ne soit identique au calcul complet (« jamais » : dépend de tout le passé) :

| Série | début 2018-01-01 | début 2019-01-01 | début 2021-01-01 |
|---|---|---|---|
| B.atr | 2 | 2 | 2 |
| B.regime | 200 | 200 | 200 |
| J.biais | 199 | 199 | 199 |
| J.dxy | 2 | 2 | 4 |
| J.mm200 | 199 | 199 | 199 |
| J.mm200s | 1399 | 1399 | 1399 |
| J.mm50 | 49 | 49 | 49 |
| J.mvrv | 1 | 1 | 1 |
| J.res20_prec | 20 | 20 | 20 |
| J.sup20_prec | 20 | 20 | 20 |
| J.var7 | 7 | 7 | 7 |
| signal.A-L | 0 | 11 | 0 |
| signal.B-L-mm200 | 72 | 0 | 140 |
| signal.B-L-mm200s | 0 | 1317 | 1021 |
| signal.B-L-mm50 | 9 | 48 | 0 |
| signal.B-S-mm200 | 38 | 0 | 145 |
| signal.B-S-mm200s | 0 | 1301 | 1011 |
| signal.B-S-mm50 | 12 | 47 | 0 |
| signal.C-L | 0 | 0 | 6 |
| signal.C-S | 16 | 13 | 0 |
| signal.D-L | 0 | 0 | 10 |
| signal.D-S | 19 | 13 | 0 |
| signal.L2 | 180 | 38 | 199 |
| signal.L3 | 33 | 198 | 140 |
| signal.L5 | 179 | 15 | 176 |
| signal.L7 | 0 | 196 | 0 |
| signal.S1 | 199 | 54 | 180 |
| signal.S3 | 196 | 90 | 199 |
| signal.S4 | 42 | 0 | 68 |

- 8 série(s) sur 37 identiques dès le premier jour (non listées). Toutes les autres se stabilisent après leur fenêtre : aucune ne dépend de tout le passé.

