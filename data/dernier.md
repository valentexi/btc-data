# Dernier relevé BTC (10/12/2026 10:44 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2026-12-09)
- **Bitcoin : 46 359 € (50 439 $)**, EUR/USD 1,0880 (BCE)
- Variation : +6,7 % sur 1 jour, -14,3 % sur 7 jours, -33,0 % sur 30 jours
- 30 derniers jours : plus haut 69 247 € (75 340 $), plus bas 37 510 € (40 811 $)
- Volatilité réalisée sur 30 jours : 81 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 61 669 € (67 096 $) | -24,8 % |
| 200 jours | 64 593 € (70 278 $) | -28,2 % |
| 200 semaines | 63 288 € (68 858 $) | -26,7 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2026-12-10 à 10:44 UTC) : -0,0052 % par 8 h, **négatif : les shorts paient les longs** ; prévision pour l'heure suivante : -0,0107 % (négatif : les shorts paient les longs) ; Deribit : -0,0152 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2026-12-09 : -0,0014 % par 8 h (négatif : les shorts paient les longs) ; moyenne sur 7 jours : 0,0051 % (positif : les longs paient les shorts)
- Intérêt ouvert sur le contrat Kraken : 2 417 BTC (relevé du 2026-12-10)
- Volatilité implicite (DVOL) : 69,5 le 2026-12-09
- Options Deribit, rapport puts/calls : 0,78 en positions ouvertes, 0,79 en volume sur 24 h (relevé du 2026-12-10)
- Échéance d'options la plus chargée : 2026-12-25, 204 173 BTC en positions ouvertes, « max pain » à 58 824 € (64 000 $)
- Fear & Greed : 5 le 2026-12-10, 13 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 0,98 le 2026-12-09

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2026-12-09 : -3 sur 10** (structure du prix -2 · positionnement +1 · blockchain +1 · macro -2 · actifs risqués -1). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 12-03 -5, 12-04 -5, 12-05 -3, 12-06 -3, 12-07 -3, 12-08 -3, 12-09 -3
- Règles mécaniques suivies en papier : aucune active (S4 : biais ≤ −5 ; L7 : biais ≥ +5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2026-12-10 04:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2026-12-09 à 46 359 € (50 439 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 63 288 € (68 858 $) | -26,7 % | cassé le 2026-11-14 (26 j), pas repris |
| Moyenne 200 jours | 64 593 € (70 278 $) | -28,2 % | cassé le 2026-11-12 (28 j), pas repris |
| Plus bas des 90 jours précédents | 37 510 € (40 811 $) | +23,6 % | repris le 2026-12-05 |

- **Long de retournement : exclu** (aucun support majeur qui tient à moins de 3 % sous le prix).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : oui ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 4,92 % (2026-12-09)
- Taux américain à 2 ans : 4,78 % (2026-12-09)
- Taux réel à 10 ans : 2,81 % (2026-12-09)
- VIX : 20,7 (2026-12-09)
- Nasdaq-100 : 26 852 points (2026-12-09)
- S&P 500 : 7 258 points (2026-12-09)
- Dollar (DXY) : 104,65 (2026-12-09)
- Brent : 89,7 $ (2026-12-09)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2026-12-09 08:00 | 48 230 $ | 49 200 $ | 47 962 $ | 44 646 € (48 575 $) |
| 2026-12-09 12:00 | 48 575 $ | 50 898 $ | 48 512 $ | 46 476 € (50 566 $) |
| 2026-12-09 16:00 | 50 565 $ | 51 081 $ | 48 788 $ | 45 879 € (49 917 $) |
| 2026-12-09 20:00 | 49 917 $ | 50 632 $ | 49 217 $ | 46 359 € (50 439 $) |
| 2026-12-10 00:00 | 50 437 $ | 50 437 $ | 48 738 $ | 44 919 € (48 872 $) |
| 2026-12-10 04:00 | 48 872 $ | 49 020 $ | 48 366 $ | 44 535 € (48 455 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2026-12-10)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Frais : 0,050 % par ordre au marché, 0,020 % par ordre limite (premier palier).
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,36 | 0,81 | 65 % | 1,49 | 1,16 |
| IREN | 1,06 | 0,46 | 21 % | 1,02 | 0,98 |
| CleanSpark (CLSK) | 0,97 | 0,49 | 24 % | 1,13 | 1,09 |
| Solana (SOL) | 1,01 | 0,84 | 71 % | 1,14 | 1,06 |
| Microsoft | 0,23 | 0,39 | 15 % | 0,23 | 0,40 |
| Meta | 0,36 | 0,40 | 16 % | 0,20 | 0,17 |
| Amazon | 0,28 | 0,41 | 17 % | 0,18 | 0,30 |
| Monday.com | 0,15 | 0,12 | 2 % | 0,23 | 0,23 |
| Nasdaq-100 | 0,29 | 0,49 | 24 % | 0,22 | 0,22 |
| S&P 500 | 0,19 | 0,49 | 24 % | 0,15 | 0,16 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Relevé complet : toutes les sources sont à jour.**

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2026-12-09 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-12-09 | 1 j | à jour | (BCE) |
| financement | historique | ok | 2026-12-09 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2026-12-10 | 0 j | à jour | (Kraken Futures, Deribit) |
| dvol | historique | ok | 2026-12-09 | 1 j | à jour | (Deribit) |
| peur_avidite | historique | ok | 2026-12-10 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-12-09 | 1 j | à jour | (Trésor américain, CBOE, Yahoo Finance) |
| onchain | différée | ok | 2026-12-09 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2026-12-10 04:00 | 0.11 j | à jour | (Coinbase, heures agrégées) |
| h1_kraken | historique | ok | 2026-12-10 09:00 | 0.03 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | ok | 2026-12-09 | 1 j | à jour | (Deribit) |
| options | instantanée | ok | 2026-12-10 | 0 j | à jour | (Deribit) |
| contrat_kraken | instantanée | ok | 2026-12-10 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers ; frais non lus) |
| actifs | différée | ok | 2026-12-09 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3630 | 2017-01-01 → 2026-12-09 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21777 | 2017-01-01 → 2026-12-10 04:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1799 | 2026-09-26 → 2026-12-10 09:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-09-26 → 2026-12-10 09:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 393 | 2025-11-12 → 2026-12-09 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 3490 | 2026-07-18 → 2026-12-10 10:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2780 | 2019-05-01 → 2026-12-09 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2087 | 2021-03-24 → 2026-12-09 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3231 | 2018-02-01 → 2026-12-10 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2544 | 2017-01-02 → 2026-12-09 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2537 | 2017-01-03 → 2026-12-09 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3630 | 2017-01-01 → 2026-12-09 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 26 | 26 | 1,4 h | 9,1 h |
| macro.csv | 1 j | 20 | 20 | 1,0 h | 14,4 h |
| peur_avidite.csv | 0 j | 26 | 26 | -22,8 h | -17,3 h |
| financement_kraken.csv | 0 j | 26 | 0 | 1,2 h | 6,7 h |
| financement_deribit.csv | 0 j | 25 | 0 | 1,2 h | 6,7 h |
| btc_jour.csv | 0 j | 26 | 0 | 1,2 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 216, financement_deribit.csv 29, h1_recent.csv 339, h4/btc_h4_2026-11.csv 113, macro.csv 42, onchain.csv 3.

Écart du contrat perpétuel Kraken au comptant Coinbase (1799 clôtures horaires communes, 2026-09-26 → 2026-12-10) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,30 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
