# Dernier relevé BTC (15/12/2026 09:35 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2026-12-14)
- **Bitcoin : 42 498 € (45 703 $)**, EUR/USD 1,0754 (BCE)
- Variation : -3,9 % sur 1 jour, -3,6 % sur 7 jours, -28,7 % sur 30 jours
- 30 derniers jours : plus haut 61 466 € (66 100 $), plus bas 37 928 € (40 788 $)
- Volatilité réalisée sur 30 jours : 82 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 59 183 € (63 645 $) | -28,2 % |
| 200 jours | 64 684 € (69 562 $) | -34,3 % |
| 200 semaines | 63 988 € (68 812 $) | -33,6 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2026-12-15 à 09:35 UTC) : -0,0022 % par 8 h, **négatif : les shorts paient les longs** ; prévision pour l'heure suivante : 0,0090 % (positif : les longs paient les shorts) ; Deribit : -0,0258 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2026-12-14 : -0,0029 % par 8 h (négatif : les shorts paient les longs) ; moyenne sur 7 jours : -0,0021 % (négatif : les shorts paient les longs)
- Intérêt ouvert sur le contrat Kraken : 2 932 BTC (relevé du 2026-12-15)
- Volatilité implicite (DVOL) : 68,3 le 2026-12-14
- Options Deribit, rapport puts/calls : 0,82 en positions ouvertes, 1,92 en volume sur 24 h (relevé du 2026-12-15)
- Échéance d'options la plus chargée : 2026-12-25, 210 955 BTC en positions ouvertes, « max pain » à 57 653 € (62 000 $)
- Fear & Greed : 5 le 2026-12-15, 7 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 0,90 le 2026-12-14

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2026-12-14 : +1 sur 10** (structure du prix -2 · positionnement +2 · blockchain +2 · macro +0 · actifs risqués -1). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 12-08 -3, 12-09 -3, 12-10 +0, 12-11 +0, 12-12 +1, 12-13 +1, 12-14 +1
- Règles mécaniques suivies en papier : aucune active (S4 : biais ≤ −5 ; L7 : biais ≥ +5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2026-12-15 04:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2026-12-14 à 42 498 € (45 703 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 63 988 € (68 812 $) | -33,6 % | cassé le 2026-11-14 (31 j), pas repris |
| Moyenne 200 jours | 64 684 € (69 562 $) | -34,3 % | cassé le 2026-11-12 (33 j), pas repris |
| Plus bas des 90 jours précédents | 37 928 € (40 788 $) | +12,0 % | repris le 2026-12-05 |

- **Long de retournement : exclu** (aucun support majeur qui tient à moins de 3 % sous le prix).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : oui ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 4,86 % (2026-12-14)
- Taux américain à 2 ans : 4,72 % (2026-12-14)
- Taux réel à 10 ans : 2,78 % (2026-12-14)
- VIX : 24,6 (2026-12-14)
- Nasdaq-100 : 25 952 points (2026-12-14)
- S&P 500 : 6 985 points (2026-12-14)
- Dollar (DXY) : 105,92 (2026-12-14)
- Brent : 84,8 $ (2026-12-14)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2026-12-14 08:00 | 47 309 $ | 47 380 $ | 46 660 $ | 43 574 € (46 859 $) |
| 2026-12-14 12:00 | 46 859 $ | 47 262 $ | 46 565 $ | 43 676 € (46 969 $) |
| 2026-12-14 16:00 | 46 969 $ | 47 235 $ | 46 418 $ | 43 487 € (46 766 $) |
| 2026-12-14 20:00 | 46 766 $ | 46 840 $ | 45 000 $ | 42 498 € (45 703 $) |
| 2026-12-15 00:00 | 45 703 $ | 45 872 $ | 45 076 $ | 41 977 € (45 142 $) |
| 2026-12-15 04:00 | 45 142 $ | 45 180 $ | 43 629 $ | 40 998 € (44 089 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2026-12-15)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,33 | 0,80 | 64 % | 1,48 | 1,15 |
| IREN | 1,01 | 0,45 | 20 % | 1,00 | 0,96 |
| CleanSpark (CLSK) | 0,93 | 0,47 | 23 % | 1,11 | 1,06 |
| Solana (SOL) | 0,99 | 0,85 | 72 % | 1,13 | 1,05 |
| Microsoft | 0,25 | 0,42 | 17 % | 0,24 | 0,42 |
| Meta | 0,35 | 0,39 | 15 % | 0,21 | 0,17 |
| Amazon | 0,29 | 0,44 | 19 % | 0,18 | 0,30 |
| Monday.com | 0,15 | 0,13 | 2 % | 0,24 | 0,25 |
| Nasdaq-100 | 0,31 | 0,52 | 27 % | 0,23 | 0,23 |
| S&P 500 | 0,20 | 0,53 | 28 % | 0,16 | 0,17 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Attention : 3 source(s) en échec ou en retard.** Une donnée absente ou périmée est « indisponible » : elle ne compte jamais en faveur d'un trade.

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2026-12-14 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-12-14 | 1 j | à jour | (BCE) |
| financement | historique | ok | 2026-12-14 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2026-12-15 | 0 j | à jour | (Kraken Futures) |
| dvol | historique | **échec** | 2026-12-14 | 1 j | à jour (lancement en échec, donnée précédente) | échec : HTTP 503 sur https://www.deribit.com/api/v2/public/get_volatility_index_data |
| peur_avidite | historique | ok | 2026-12-15 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-12-14 | 1 j | à jour | (Trésor américain, CBOE, Yahoo Finance) |
| onchain | différée | ok | 2026-12-14 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2026-12-15 04:00 | 0.07 j | à jour | (Coinbase, heures agrégées) |
| h1_kraken | historique | ok | 2026-12-15 08:00 | 0.02 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | **échec** | 2026-12-14 | 1 j | à jour (lancement en échec, donnée précédente) | échec : aucun relevé ; interrompu au 2026-12-11 : HTTP 503 sur https://www.deribit.com/api/v2/public/get_funding_rate_history |
| options | instantanée | **échec** | 2026-12-15 | 0 j | à jour (lancement en échec, donnée précédente) | échec : HTTP 503 sur https://www.deribit.com/api/v2/public/get_book_summary_by_currency |
| contrat_kraken | instantanée | ok | 2026-12-15 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers ; frais non lus) |
| actifs | différée | ok | 2026-12-14 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3635 | 2017-01-01 → 2026-12-14 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21807 | 2017-01-01 → 2026-12-15 04:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1799 | 2026-10-01 → 2026-12-15 08:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-10-01 → 2026-12-15 08:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 398 | 2025-11-12 → 2026-12-14 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 3609 | 2026-07-18 → 2026-12-15 09:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2785 | 2019-05-01 → 2026-12-14 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2092 | 2021-03-24 → 2026-12-14 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3236 | 2018-02-01 → 2026-12-15 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2547 | 2017-01-02 → 2026-12-14 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2540 | 2017-01-03 → 2026-12-14 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3635 | 2017-01-01 → 2026-12-14 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 31 | 31 | 1,0 h | 9,1 h |
| macro.csv | 1 j | 23 | 23 | 0,8 h | 14,4 h |
| peur_avidite.csv | 0 j | 31 | 31 | -23,2 h | -17,3 h |
| financement_kraken.csv | 0 j | 31 | 0 | 0,8 h | 6,7 h |
| financement_deribit.csv | 0 j | 30 | 0 | 0,8 h | 6,7 h |
| btc_jour.csv | 0 j | 31 | 0 | 0,8 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 240, financement_deribit.csv 44, h1_recent.csv 343, h4/btc_h4_2026-11.csv 113, h4/btc_h4_2026-12.csv 2, macro.csv 42, onchain.csv 3.

Écart du contrat perpétuel Kraken au comptant Coinbase (1799 clôtures horaires communes, 2026-10-01 → 2026-12-15) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,30 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
