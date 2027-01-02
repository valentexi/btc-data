# Dernier relevé BTC (02/01/2027 11:48 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2027-01-01)
- **Bitcoin : 44 705 € (47 320 $)**, EUR/USD 1,0585 (BCE)
- Variation : -4,0 % sur 1 jour, -5,1 % sur 7 jours, -19,6 % sur 30 jours
- 30 derniers jours : plus haut 56 273 € (59 565 $), plus bas 38 534 € (40 788 $)
- Volatilité réalisée sur 30 jours : 90 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 50 108 € (53 039 $) | -10,8 % |
| 200 jours | 64 167 € (67 921 $) | -30,3 % |
| 200 semaines | 65 049 € (68 854 $) | -31,3 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2027-01-02 à 11:48 UTC) : -0,0033 % par 8 h, **négatif : les shorts paient les longs** ; prévision pour l'heure suivante : -0,0036 % (négatif : les shorts paient les longs) ; Deribit : 0,0001 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2027-01-01 : 0,0004 % par 8 h (positif : les longs paient les shorts) ; moyenne sur 7 jours : 0,0020 % (positif : les longs paient les shorts)
- Intérêt ouvert sur le contrat Kraken : 2 395 BTC (relevé du 2027-01-02)
- Volatilité implicite (DVOL) : 61,5 le 2027-01-01
- Options Deribit, rapport puts/calls : 0,78 en positions ouvertes, 2,05 en volume sur 24 h (relevé du 2027-01-02)
- Échéance d'options la plus chargée : 2027-01-29, 87 759 BTC en positions ouvertes, « max pain » à 49 126 € (52 000 $)
- Fear & Greed : 12 le 2027-01-02, 15 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 0,96 le 2027-01-01

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2027-01-01 : +0 sur 10** (structure du prix -2 · positionnement +1 · blockchain +2 · macro -2 · actifs risqués +1). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 12-26 +0, 12-27 +2, 12-28 +2, 12-29 +0, 12-30 +0, 12-31 -1, 01-01 +0
- Règles mécaniques suivies en papier : aucune active (S4 : biais ≤ −5 ; L7 : biais ≥ +5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2027-01-02 04:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2027-01-01 à 44 705 € (47 320 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 65 049 € (68 854 $) | -31,3 % | cassé le 2026-11-14 (49 j), pas repris |
| Moyenne 200 jours | 64 167 € (67 921 $) | -30,3 % | cassé le 2026-11-12 (51 j), pas repris |
| Plus bas des 90 jours précédents | 38 534 € (40 788 $) | +16,0 % | tient |

- **Long de retournement : exclu** (aucun support majeur qui tient à moins de 3 % sous le prix).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : oui ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 5,20 % (2026-12-31)
- Taux américain à 2 ans : 4,83 % (2026-12-30)
- Taux réel à 10 ans : 2,90 % (2026-12-30)
- VIX : 17,7 (2026-12-31)
- Nasdaq-100 : 27 264 points (2026-12-31)
- S&P 500 : 7 266 points (2026-12-31)
- Dollar (DXY) : 107,44 (2026-12-31)
- Brent : 90,3 $ (2026-12-31)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2027-01-01 08:00 | 49 345 $ | 49 596 $ | 49 303 $ | 46 673 € (49 403 $) |
| 2027-01-01 12:00 | 49 403 $ | 49 544 $ | 48 629 $ | 46 329 € (49 039 $) |
| 2027-01-01 16:00 | 49 039 $ | 49 344 $ | 48 879 $ | 46 316 € (49 026 $) |
| 2027-01-01 20:00 | 49 026 $ | 49 080 $ | 46 975 $ | 44 705 € (47 320 $) |
| 2027-01-02 00:00 | 47 320 $ | 47 338 $ | 46 346 $ | 44 625 € (47 236 $) |
| 2027-01-02 04:00 | 47 236 $ | 47 236 $ | 46 651 $ | 44 149 € (46 732 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2027-01-02)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,19 | 0,76 | 58 % | 1,45 | 1,14 |
| IREN | 0,88 | 0,37 | 14 % | 0,92 | 0,94 |
| CleanSpark (CLSK) | 0,82 | 0,40 | 16 % | 1,03 | 1,05 |
| Solana (SOL) | 0,90 | 0,85 | 72 % | 1,11 | 1,04 |
| Microsoft | 0,27 | 0,45 | 20 % | 0,24 | 0,41 |
| Meta | 0,27 | 0,35 | 12 % | 0,20 | 0,17 |
| Amazon | 0,27 | 0,42 | 18 % | 0,18 | 0,29 |
| Monday.com | 0,22 | 0,21 | 5 % | 0,23 | 0,25 |
| Nasdaq-100 | 0,27 | 0,44 | 20 % | 0,22 | 0,23 |
| S&P 500 | 0,20 | 0,48 | 23 % | 0,15 | 0,18 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Attention : 1 source(s) en échec ou en retard.** Une donnée absente ou périmée est « indisponible » : elle ne compte jamais en faveur d'un trade.

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2027-01-01 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-12-31 | 2 j | à jour | (BCE) |
| financement | historique | ok | 2027-01-01 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2027-01-02 | 0 j | à jour | (Kraken Futures, Deribit) |
| dvol | historique | **échec** | 2027-01-01 | 1 j | à jour (lancement en échec, donnée précédente) | échec : HTTP 400 sur https://www.deribit.com/api/v2/public/get_volatility_index_data |
| peur_avidite | historique | ok | 2027-01-02 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-12-31 | 2 j | à jour | (Trésor américain, CBOE, Yahoo Finance ; séries manquantes : taux_2ans, taux_reel_10ans) |
| onchain | différée | ok | 2027-01-01 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2027-01-02 04:00 | 0.16 j | à jour | (Coinbase, heures agrégées) |
| h1_kraken | historique | ok | 2027-01-02 10:00 | 0.03 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | ok | 2027-01-01 | 1 j | à jour | (Deribit) |
| options | instantanée | ok | 2027-01-02 | 0 j | à jour | (Deribit) |
| contrat_kraken | instantanée | ok | 2027-01-02 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers ; frais non lus) |
| actifs | différée | ok | 2027-01-01 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3653 | 2017-01-01 → 2027-01-01 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21915 | 2017-01-01 → 2027-01-02 04:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1799 | 2026-10-19 → 2027-01-02 10:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-10-19 → 2027-01-02 10:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 416 | 2025-11-12 → 2027-01-01 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 4043 | 2026-07-18 → 2027-01-02 11:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2803 | 2019-05-01 → 2027-01-01 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2110 | 2021-03-24 → 2027-01-01 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3254 | 2018-02-01 → 2027-01-02 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2559 | 2017-01-02 → 2026-12-31 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2552 | 2017-01-03 → 2026-12-31 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3653 | 2017-01-01 → 2027-01-01 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 49 | 49 | 0,8 h | 9,1 h |
| macro.csv | 1 j | 35 | 35 | 0,7 h | 14,4 h |
| peur_avidite.csv | 0 j | 49 | 49 | -23,3 h | -17,1 h |
| financement_kraken.csv | 0 j | 49 | 0 | 0,7 h | 6,7 h |
| financement_deribit.csv | 0 j | 48 | 0 | 0,7 h | 6,7 h |
| btc_jour.csv | 0 j | 49 | 0 | 0,7 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 240, financement_deribit.csv 95, h1_recent.csv 346, h4/btc_h4_2026-11.csv 113, h4/btc_h4_2026-12.csv 3, macro.csv 63, onchain.csv 42.

Écart du contrat perpétuel Kraken au comptant Coinbase (1799 clôtures horaires communes, 2026-10-19 → 2027-01-02) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,74 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
