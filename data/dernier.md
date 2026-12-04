# Dernier relevé BTC (04/12/2026 00:42 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2026-12-03)
- **Bitcoin : 48 723 € (52 753 $)**, EUR/USD 1,0827 (BCE)
- Variation : -10,4 % sur 1 jour, -12,8 % sur 7 jours, -31,8 % sur 30 jours
- 30 derniers jours : plus haut 74 934 € (81 131 $), plus bas 46 855 € (50 730 $)
- Volatilité réalisée sur 30 jours : 55 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 65 884 € (71 332 $) | -26,0 % |
| 200 jours | 65 745 € (71 182 $) | -25,9 % |
| 200 semaines | 63 182 € (68 407 $) | -22,9 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2026-12-04 à 00:42 UTC) : 0,0207 % par 8 h, **positif : les longs paient les shorts** ; prévision pour l'heure suivante : 0,0209 % (positif : les longs paient les shorts) ; Deribit : -0,0075 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2026-12-03 : 0,0086 % par 8 h (positif : les longs paient les shorts) ; moyenne sur 7 jours : 0,0047 % (positif : les longs paient les shorts)
- Intérêt ouvert sur le contrat Kraken : 2 362 BTC (relevé du 2026-12-04)
- Volatilité implicite (DVOL) : 74,1 le 2026-12-03
- Options Deribit, rapport puts/calls : 0,81 en positions ouvertes, 1,78 en volume sur 24 h (relevé du 2026-12-04)
- Échéance d'options la plus chargée : 2026-12-25, 188 533 BTC en positions ouvertes, « max pain » à 61 882 € (67 000 $)
- Fear & Greed : 6 le 2026-12-04, 12 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 1,12 le 2026-12-02

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2026-12-03 : -5 sur 10** (structure du prix -2 · positionnement +1 · blockchain -1 · macro -2 · actifs risqués -1). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 11-27 -4, 11-28 -2, 11-29 -3, 11-30 -3, 12-01 -3, 12-02 -5, 12-03 -5
- Règles mécaniques suivies en papier : **S4 active** (short quand le biais mécanique est ≤ −5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2026-12-03 20:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2026-12-03 à 48 723 € (52 753 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 63 182 € (68 407 $) | -22,9 % | cassé le 2026-11-14 (20 j), pas repris |
| Moyenne 200 jours | 65 745 € (71 182 $) | -25,9 % | cassé le 2026-11-12 (22 j), pas repris |
| Plus bas des 90 jours précédents | 50 901 € (55 111 $) | -4,3 % | cassé le 2026-12-03 (1 j), pas repris |

- **Long de retournement : exclu** (support majeur cassé depuis moins de 10 jours sans reprise en clôture (plus bas des 90 jours précédents)).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : non ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 5,08 % (2026-12-03)
- Taux américain à 2 ans : 4,74 % (2026-11-30)
- Taux réel à 10 ans : 2,78 % (2026-11-30)
- VIX : 18,4 (2026-12-02)
- Nasdaq-100 : 27 611 points (2026-12-03)
- S&P 500 : 7 406 points (2026-12-03)
- Dollar (DXY) : 105,05 (2026-12-03)
- Brent : 90,2 $ (2026-12-03)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2026-12-03 00:00 | 58 857 $ | 59 565 $ | 58 857 $ | 54 768 € (59 298 $) |
| 2026-12-03 04:00 | 59 298 $ | 59 375 $ | 55 763 $ | 51 776 € (56 057 $) |
| 2026-12-03 08:00 | 56 057 $ | 56 355 $ | 52 033 $ | 48 391 € (52 393 $) |
| 2026-12-03 12:00 | 52 398 $ | 54 729 $ | 50 730 $ | 50 432 € (54 603 $) |
| 2026-12-03 16:00 | 54 602 $ | 55 004 $ | 50 896 $ | 47 346 € (51 261 $) |
| 2026-12-03 20:00 | 51 263 $ | 54 468 $ | 51 074 $ | 48 723 € (52 753 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2026-12-04)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Frais : 0,050 % par ordre au marché, 0,020 % par ordre limite (premier palier).
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,72 | 0,84 | 71 % | 1,59 | 1,34 |
| IREN | 1,27 | 0,45 | 20 % | 1,08 | 1,06 |
| CleanSpark (CLSK) | 1,01 | 0,42 | 18 % | 1,17 | 1,19 |
| Solana (SOL) | 1,23 | 0,86 | 74 % | 1,23 | 1,22 |
| Microsoft | 0,30 | 0,44 | 20 % | 0,24 | 0,42 |
| Meta | 0,55 | 0,47 | 22 % | 0,21 | 0,21 |
| Amazon | 0,39 | 0,47 | 22 % | 0,19 | 0,34 |
| Monday.com | 0,25 | 0,16 | 3 % | 0,26 | 0,27 |
| Nasdaq-100 | 0,39 | 0,53 | 28 % | 0,23 | 0,22 |
| S&P 500 | 0,26 | 0,56 | 31 % | 0,16 | 0,17 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Relevé complet : toutes les sources sont à jour.**

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2026-12-03 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-12-03 | 1 j | à jour | (BCE) |
| financement | historique | ok | 2026-12-03 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2026-12-04 | 0 j | à jour | (Kraken Futures, Deribit) |
| dvol | historique | ok | 2026-12-03 | 1 j | à jour | (Deribit) |
| peur_avidite | historique | ok | 2026-12-04 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-12-03 | 1 j | à jour | (Trésor américain, CBOE, Yahoo Finance ; séries manquantes : taux_2ans, taux_reel_10ans) |
| onchain | différée | ok | 2026-12-03 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2026-12-03 20:00 | 0.03 j | à jour | (Coinbase, heures agrégées) |
| h1_kraken | historique | ok | 2026-12-03 23:00 | 0.03 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | ok | 2026-12-03 | 1 j | à jour | (Deribit) |
| options | instantanée | ok | 2026-12-04 | 0 j | à jour | (Deribit) |
| contrat_kraken | instantanée | ok | 2026-12-04 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers) |
| actifs | différée | ok | 2026-12-03 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3624 | 2017-01-01 → 2026-12-03 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21739 | 2017-01-01 → 2026-12-03 20:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1799 | 2026-09-20 → 2026-12-03 23:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-09-20 → 2026-12-03 23:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 387 | 2025-11-12 → 2026-12-03 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 3336 | 2026-07-18 → 2026-12-04 00:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2774 | 2019-05-01 → 2026-12-03 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2081 | 2021-03-24 → 2026-12-03 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3225 | 2018-02-01 → 2026-12-04 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2540 | 2017-01-02 → 2026-12-03 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2532 | 2017-01-03 → 2026-12-03 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3624 | 2017-01-01 → 2026-12-03 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 20 | 20 | 3,2 h | 9,1 h |
| macro.csv | 1 j | 15 | 15 | 1,6 h | 14,4 h |
| peur_avidite.csv | 0 j | 20 | 20 | -21,5 h | -17,3 h |
| financement_kraken.csv | 0 j | 20 | 0 | 2,5 h | 6,7 h |
| financement_deribit.csv | 0 j | 19 | 0 | 2,8 h | 6,7 h |
| btc_jour.csv | 0 j | 20 | 0 | 2,5 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 216, financement_deribit.csv 10, h1_recent.csv 337, h4/btc_h4_2026-11.csv 113, macro.csv 18.

Écart du contrat perpétuel Kraken au comptant Coinbase (1799 clôtures horaires communes, 2026-09-20 → 2026-12-03) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,30 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
