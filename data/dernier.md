# Dernier relevé BTC (05/12/2026 06:10 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2026-12-04)
- **Bitcoin : 42 073 € (45 443 $)**, EUR/USD 1,0801 (BCE)
- Variation : -13,9 % sur 1 jour, -24,1 % sur 7 jours, -43,5 % sur 30 jours
- 30 derniers jours : plus haut 74 848 € (80 844 $), plus bas 38 588 € (41 679 $)
- Volatilité réalisée sur 30 jours : 68 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 65 363 € (70 599 $) | -35,6 % |
| 200 jours | 65 757 € (71 024 $) | -36,0 % |
| 200 semaines | 63 294 € (68 364 $) | -33,5 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2026-12-05 à 06:10 UTC) : 0,0062 % par 8 h, **positif : les longs paient les shorts** ; prévision pour l'heure suivante : -0,0003 % (négatif : les shorts paient les longs) ; Deribit : -0,1146 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2026-12-04 : 0,0138 % par 8 h (positif : les longs paient les shorts) ; moyenne sur 7 jours : 0,0064 % (positif : les longs paient les shorts)
- Intérêt ouvert sur le contrat Kraken : 2 214 BTC (relevé du 2026-12-05)
- Volatilité implicite (DVOL) : 132,2 le 2026-12-04
- Options Deribit, rapport puts/calls : 0,82 en positions ouvertes, 0,80 en volume sur 24 h (relevé du 2026-12-05)
- Échéance d'options la plus chargée : 2026-12-25, 202 134 BTC en positions ouvertes, « max pain » à 60 180 € (65 000 $)
- Fear & Greed : 9 le 2026-12-05, 10 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 0,87 le 2026-12-04

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2026-12-04 : -5 sur 10** (structure du prix -2 · positionnement +1 · blockchain -1 · macro -2 · actifs risqués -1). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 11-28 -2, 11-29 -3, 11-30 -3, 12-01 -3, 12-02 -5, 12-03 -5, 12-04 -5
- Règles mécaniques suivies en papier : **S4 active** (short quand le biais mécanique est ≤ −5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2026-12-05 00:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2026-12-04 à 42 073 € (45 443 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 63 294 € (68 364 $) | -33,5 % | cassé le 2026-11-14 (21 j), pas repris |
| Moyenne 200 jours | 65 757 € (71 024 $) | -36,0 % | cassé le 2026-11-12 (23 j), pas repris |
| Plus bas des 90 jours précédents | 46 968 € (50 730 $) | -10,4 % | cassé le 2026-12-03 (2 j), pas repris |

- **Long de retournement : exclu** (support majeur cassé depuis moins de 10 jours sans reprise en clôture (plus bas des 90 jours précédents)).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : non ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 5,08 % (2026-12-03)
- Taux américain à 2 ans : 4,86 % (2026-12-03)
- Taux réel à 10 ans : 2,95 % (2026-12-03)
- VIX : 21,7 (2026-12-04)
- Nasdaq-100 : 26 895 points (2026-12-04)
- S&P 500 : 7 297 points (2026-12-04)
- Dollar (DXY) : 104,90 (2026-12-04)
- Brent : 91,6 $ (2026-12-04)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2026-12-04 04:00 | 51 942 $ | 52 565 $ | 50 084 $ | 46 763 € (50 509 $) |
| 2026-12-04 08:00 | 50 508 $ | 51 799 $ | 50 001 $ | 47 245 € (51 030 $) |
| 2026-12-04 12:00 | 51 028 $ | 52 686 $ | 50 641 $ | 47 271 € (51 058 $) |
| 2026-12-04 16:00 | 51 054 $ | 51 389 $ | 48 533 $ | 45 068 € (48 678 $) |
| 2026-12-04 20:00 | 48 678 $ | 48 858 $ | 41 679 $ | 42 073 € (45 443 $) |
| 2026-12-05 00:00 | 45 429 $ | 45 871 $ | 42 999 $ | 40 782 € (44 048 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2026-12-05)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Frais : 0,050 % par ordre au marché, 0,020 % par ordre limite (premier palier).
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,41 | 0,80 | 64 % | 1,50 | 1,16 |
| IREN | 1,14 | 0,47 | 22 % | 1,05 | 0,99 |
| CleanSpark (CLSK) | 0,95 | 0,46 | 21 % | 1,13 | 1,10 |
| Solana (SOL) | 1,04 | 0,80 | 63 % | 1,17 | 1,06 |
| Microsoft | 0,29 | 0,49 | 24 % | 0,24 | 0,39 |
| Meta | 0,40 | 0,41 | 17 % | 0,20 | 0,16 |
| Amazon | 0,32 | 0,44 | 20 % | 0,18 | 0,29 |
| Monday.com | 0,19 | 0,15 | 2 % | 0,24 | 0,23 |
| Nasdaq-100 | 0,34 | 0,53 | 28 % | 0,23 | 0,21 |
| S&P 500 | 0,22 | 0,54 | 29 % | 0,15 | 0,16 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Relevé complet : toutes les sources sont à jour.**

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2026-12-04 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-12-04 | 1 j | à jour | (BCE) |
| financement | historique | ok | 2026-12-04 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2026-12-05 | 0 j | à jour | (Kraken Futures, Deribit) |
| dvol | historique | ok | 2026-12-04 | 1 j | à jour | (Deribit) |
| peur_avidite | historique | ok | 2026-12-05 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-12-04 | 1 j | à jour | (Trésor américain, CBOE, Yahoo Finance) |
| onchain | différée | ok | 2026-12-04 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2026-12-05 00:00 | 0.09 j | à jour | (Coinbase, heures agrégées) |
| h1_kraken | historique | ok | 2026-12-05 05:00 | 0.01 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | ok | 2026-12-04 | 1 j | à jour | (Deribit) |
| options | instantanée | ok | 2026-12-05 | 0 j | à jour | (Deribit) |
| contrat_kraken | instantanée | ok | 2026-12-05 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers) |
| actifs | différée | ok | 2026-12-04 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3625 | 2017-01-01 → 2026-12-04 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21746 | 2017-01-01 → 2026-12-05 00:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1799 | 2026-09-21 → 2026-12-05 05:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-09-21 → 2026-12-05 05:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 388 | 2025-11-12 → 2026-12-04 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 3366 | 2026-07-18 → 2026-12-05 06:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2775 | 2019-05-01 → 2026-12-04 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2082 | 2021-03-24 → 2026-12-04 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3226 | 2018-02-01 → 2026-12-05 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2541 | 2017-01-02 → 2026-12-04 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2533 | 2017-01-03 → 2026-12-04 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3625 | 2017-01-01 → 2026-12-04 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 21 | 21 | 2,8 h | 9,1 h |
| macro.csv | 1 j | 16 | 16 | 1,4 h | 14,4 h |
| peur_avidite.csv | 0 j | 21 | 21 | -21,8 h | -17,3 h |
| financement_kraken.csv | 0 j | 21 | 0 | 2,2 h | 6,7 h |
| financement_deribit.csv | 0 j | 20 | 0 | 2,5 h | 6,7 h |
| btc_jour.csv | 0 j | 21 | 0 | 2,2 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 216, financement_deribit.csv 15, h1_recent.csv 337, h4/btc_h4_2026-11.csv 113, macro.csv 38.

Écart du contrat perpétuel Kraken au comptant Coinbase (1799 clôtures horaires communes, 2026-09-21 → 2026-12-05) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,30 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
