# Dernier relevé BTC (11/12/2026 20:58 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2026-12-10)
- **Bitcoin : 43 191 € (46 884 $)**, EUR/USD 1,0855 (BCE)
- Variation : -7,0 % sur 1 jour, -11,1 % sur 7 jours, -36,4 % sur 30 jours
- 30 derniers jours : plus haut 68 850 € (74 737 $), plus bas 37 596 € (40 811 $)
- Volatilité réalisée sur 30 jours : 84 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 61 127 € (66 353 $) | -29,3 % |
| 200 jours | 64 604 € (70 127 $) | -33,1 % |
| 200 semaines | 63 135 € (68 533 $) | -31,6 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2026-12-11 à 20:57 UTC) : -0,0074 % par 8 h, **négatif : les shorts paient les longs** ; prévision pour l'heure suivante : -0,0121 % (négatif : les shorts paient les longs) ; Deribit : -0,0116 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2026-12-10 : -0,0033 % par 8 h (négatif : les shorts paient les longs) ; moyenne sur 7 jours : 0,0034 % (positif : les longs paient les shorts)
- Intérêt ouvert sur le contrat Kraken : 2 849 BTC (relevé du 2026-12-11)
- Volatilité implicite (DVOL) : 73,3 le 2026-12-10
- Options Deribit, rapport puts/calls : 0,79 en positions ouvertes, 1,37 en volume sur 24 h (relevé du 2026-12-11)
- Échéance d'options la plus chargée : 2026-12-25, 204 495 BTC en positions ouvertes, « max pain » à 58 959 € (64 000 $)
- Fear & Greed : 5 le 2026-12-11, 6 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 0,92 le 2026-12-10

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2026-12-10 : +0 sur 10** (structure du prix -2 · positionnement +2 · blockchain +1 · macro +0 · actifs risqués -1). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 12-04 -5, 12-05 -3, 12-06 -3, 12-07 -3, 12-08 -3, 12-09 -3, 12-10 +0
- Règles mécaniques suivies en papier : aucune active (S4 : biais ≤ −5 ; L7 : biais ≥ +5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2026-12-11 16:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2026-12-10 à 43 191 € (46 884 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 63 135 € (68 533 $) | -31,6 % | cassé le 2026-11-14 (27 j), pas repris |
| Moyenne 200 jours | 64 604 € (70 127 $) | -33,1 % | cassé le 2026-11-12 (29 j), pas repris |
| Plus bas des 90 jours précédents | 37 596 € (40 811 $) | +14,9 % | repris le 2026-12-05 |

- **Long de retournement : exclu** (aucun support majeur qui tient à moins de 3 % sous le prix).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : oui ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 4,93 % (2026-12-10)
- Taux américain à 2 ans : 4,78 % (2026-12-10)
- Taux réel à 10 ans : 2,80 % (2026-12-10)
- VIX : 26,2 (2026-12-10)
- Nasdaq-100 : 25 980 points (2026-12-10)
- S&P 500 : 7 047 points (2026-12-10)
- Dollar (DXY) : 105,67 (2026-12-10)
- Brent : 90,2 $ (2026-12-10)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2026-12-10 20:00 | 47 457 $ | 47 626 $ | 46 651 $ | 43 191 € (46 884 $) |
| 2026-12-11 00:00 | 46 883 $ | 47 432 $ | 46 293 $ | 42 938 € (46 609 $) |
| 2026-12-11 04:00 | 46 609 $ | 46 986 $ | 46 160 $ | 42 615 € (46 259 $) |
| 2026-12-11 08:00 | 46 259 $ | 47 118 $ | 46 223 $ | 43 219 € (46 914 $) |
| 2026-12-11 12:00 | 46 914 $ | 46 987 $ | 45 617 $ | 43 004 € (46 681 $) |
| 2026-12-11 16:00 | 46 681 $ | 47 026 $ | 46 394 $ | 42 940 € (46 611 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2026-12-11)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,35 | 0,81 | 66 % | 1,48 | 1,15 |
| IREN | 1,02 | 0,46 | 21 % | 1,01 | 0,96 |
| CleanSpark (CLSK) | 0,94 | 0,48 | 23 % | 1,11 | 1,06 |
| Solana (SOL) | 1,01 | 0,85 | 72 % | 1,14 | 1,06 |
| Microsoft | 0,25 | 0,42 | 18 % | 0,24 | 0,41 |
| Meta | 0,34 | 0,39 | 15 % | 0,20 | 0,16 |
| Amazon | 0,29 | 0,43 | 19 % | 0,18 | 0,31 |
| Monday.com | 0,19 | 0,17 | 3 % | 0,24 | 0,25 |
| Nasdaq-100 | 0,30 | 0,51 | 26 % | 0,23 | 0,23 |
| S&P 500 | 0,20 | 0,52 | 27 % | 0,16 | 0,17 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Relevé complet : toutes les sources sont à jour.**

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2026-12-10 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-12-11 | 0 j | à jour | (BCE) |
| financement | historique | ok | 2026-12-10 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2026-12-11 | 0 j | à jour | (Kraken Futures, Deribit) |
| dvol | historique | ok | 2026-12-10 | 1 j | à jour | (Deribit) |
| peur_avidite | historique | ok | 2026-12-11 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-12-10 | 1 j | à jour | (Trésor américain, CBOE, Yahoo Finance) |
| onchain | différée | ok | 2026-12-10 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2026-12-11 16:00 | 0.04 j | à jour | (Coinbase, heures agrégées) |
| h1_kraken | historique | ok | 2026-12-11 19:00 | 0.04 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | ok | 2026-12-10 | 1 j | à jour | (Deribit) |
| options | instantanée | ok | 2026-12-11 | 0 j | à jour | (Deribit) |
| contrat_kraken | instantanée | ok | 2026-12-11 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers ; frais non lus) |
| actifs | différée | ok | 2026-12-10 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3631 | 2017-01-01 → 2026-12-10 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21786 | 2017-01-01 → 2026-12-11 16:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1799 | 2026-09-27 → 2026-12-11 19:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-09-27 → 2026-12-11 19:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 394 | 2025-11-12 → 2026-12-10 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 3524 | 2026-07-18 → 2026-12-11 20:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2781 | 2019-05-01 → 2026-12-10 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2088 | 2021-03-24 → 2026-12-10 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3232 | 2018-02-01 → 2026-12-11 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2546 | 2017-01-02 → 2026-12-11 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2538 | 2017-01-03 → 2026-12-10 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3631 | 2017-01-01 → 2026-12-10 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 27 | 27 | 1,2 h | 9,1 h |
| macro.csv | 1 j | 21 | 21 | 0,8 h | 14,4 h |
| peur_avidite.csv | 0 j | 27 | 27 | -22,9 h | -17,3 h |
| financement_kraken.csv | 0 j | 27 | 0 | 1,1 h | 6,7 h |
| financement_deribit.csv | 0 j | 26 | 0 | 1,2 h | 6,7 h |
| btc_jour.csv | 0 j | 27 | 0 | 1,1 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 216, financement_deribit.csv 32, h1_recent.csv 339, h4/btc_h4_2026-11.csv 113, macro.csv 42, onchain.csv 3.

Écart du contrat perpétuel Kraken au comptant Coinbase (1799 clôtures horaires communes, 2026-09-27 → 2026-12-11) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,30 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
