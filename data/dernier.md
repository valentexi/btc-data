# Dernier relevé BTC (24/12/2026 10:09 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2026-12-23)
- **Bitcoin : 44 018 € (47 003 $)**, EUR/USD 1,0678 (BCE)
- Variation : -2,0 % sur 1 jour, +6,9 % sur 7 jours, -23,2 % sur 30 jours
- 30 derniers jours : plus haut 58 178 € (62 123 $), plus bas 38 198 € (40 788 $)
- Volatilité réalisée sur 30 jours : 86 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 54 087 € (57 754 $) | -18,6 % |
| 200 jours | 64 226 € (68 580 $) | -31,5 % |
| 200 semaines | 64 684 € (69 070 $) | -31,9 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2026-12-24 à 10:09 UTC) : 0,0085 % par 8 h, **positif : les longs paient les shorts** ; prévision pour l'heure suivante : -0,0012 % (négatif : les shorts paient les longs) ; Deribit : 0,0001 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2026-12-23 : 0,0060 % par 8 h (positif : les longs paient les shorts) ; moyenne sur 7 jours : 0,0078 % (positif : les longs paient les shorts)
- Intérêt ouvert sur le contrat Kraken : 2 353 BTC (relevé du 2026-12-24)
- Volatilité implicite (DVOL) : 63,9 le 2026-12-23
- Options Deribit, rapport puts/calls : 0,69 en positions ouvertes, 0,93 en volume sur 24 h (relevé du 2026-12-24)
- Échéance d'options la plus chargée : 2026-12-25, 195 183 BTC en positions ouvertes, « max pain » à 56 190 € (60 000 $)
- Fear & Greed : 13 le 2026-12-24, 8 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 0,95 le 2026-12-23

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2026-12-23 : +0 sur 10** (structure du prix -2 · positionnement +1 · blockchain +2 · macro -2 · actifs risqués +1). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 12-17 +1, 12-18 +0, 12-19 +0, 12-20 +0, 12-21 +0, 12-22 +0, 12-23 +0
- Règles mécaniques suivies en papier : aucune active (S4 : biais ≤ −5 ; L7 : biais ≥ +5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2026-12-24 04:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2026-12-23 à 44 018 € (47 003 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 64 684 € (69 070 $) | -31,9 % | cassé le 2026-11-14 (40 j), pas repris |
| Moyenne 200 jours | 64 226 € (68 580 $) | -31,5 % | cassé le 2026-11-12 (42 j), pas repris |
| Plus bas des 90 jours précédents | 38 198 € (40 788 $) | +15,2 % | tient |

- **Long de retournement : exclu** (aucun support majeur qui tient à moins de 3 % sous le prix).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : non ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 5,03 % (2026-12-23)
- Taux américain à 2 ans : 4,86 % (2026-12-23)
- Taux réel à 10 ans : 2,86 % (2026-12-23)
- VIX : 15,7 (2026-12-23)
- Nasdaq-100 : 27 865 points (2026-12-23)
- S&P 500 : 7 378 points (2026-12-23)
- Dollar (DXY) : 106,37 (2026-12-23)
- Brent : 90,7 $ (2026-12-23)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2026-12-23 08:00 | 47 380 $ | 47 418 $ | 46 964 $ | 44 182 € (47 177 $) |
| 2026-12-23 12:00 | 47 177 $ | 47 360 $ | 46 073 $ | 43 657 € (46 616 $) |
| 2026-12-23 16:00 | 46 616 $ | 47 101 $ | 46 581 $ | 44 044 € (47 030 $) |
| 2026-12-23 20:00 | 47 030 $ | 47 313 $ | 46 770 $ | 44 018 € (47 003 $) |
| 2026-12-24 00:00 | 47 003 $ | 47 223 $ | 46 850 $ | 44 117 € (47 108 $) |
| 2026-12-24 04:00 | 47 109 $ | 47 922 $ | 47 072 $ | 44 729 € (47 762 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2026-12-24)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,22 | 0,77 | 59 % | 1,46 | 1,14 |
| IREN | 0,90 | 0,38 | 14 % | 0,93 | 0,93 |
| CleanSpark (CLSK) | 0,84 | 0,40 | 16 % | 1,05 | 1,02 |
| Solana (SOL) | 0,92 | 0,84 | 71 % | 1,12 | 1,05 |
| Microsoft | 0,28 | 0,44 | 19 % | 0,24 | 0,42 |
| Meta | 0,30 | 0,36 | 13 % | 0,21 | 0,17 |
| Amazon | 0,30 | 0,44 | 19 % | 0,18 | 0,30 |
| Monday.com | 0,23 | 0,21 | 4 % | 0,24 | 0,25 |
| Nasdaq-100 | 0,29 | 0,46 | 21 % | 0,22 | 0,23 |
| S&P 500 | 0,21 | 0,50 | 25 % | 0,15 | 0,18 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Attention : 1 source(s) en échec ou en retard.** Une donnée absente ou périmée est « indisponible » : elle ne compte jamais en faveur d'un trade.

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2026-12-23 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-12-23 | 1 j | à jour | (BCE) |
| financement | historique | ok | 2026-12-23 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2026-12-24 | 0 j | à jour | (Kraken Futures, Deribit) |
| dvol | historique | **échec** | 2026-12-23 | 1 j | à jour (lancement en échec, donnée précédente) | échec : HTTP 400 sur https://www.deribit.com/api/v2/public/get_volatility_index_data |
| peur_avidite | historique | ok | 2026-12-24 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-12-23 | 1 j | à jour | (Trésor américain, CBOE, Yahoo Finance) |
| onchain | différée | ok | 2026-12-23 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2026-12-24 04:00 | 0.09 j | à jour | (Coinbase, heures agrégées) |
| h1_kraken | historique | ok | 2026-12-24 09:00 | 0.01 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | ok | 2026-12-23 | 1 j | à jour | (Deribit) |
| options | instantanée | ok | 2026-12-24 | 0 j | à jour | (Deribit) |
| contrat_kraken | instantanée | ok | 2026-12-24 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers ; frais non lus) |
| actifs | différée | ok | 2026-12-23 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3644 | 2017-01-01 → 2026-12-23 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21861 | 2017-01-01 → 2026-12-24 04:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1799 | 2026-10-10 → 2026-12-24 09:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-10-10 → 2026-12-24 09:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 407 | 2025-11-12 → 2026-12-23 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 3826 | 2026-07-18 → 2026-12-24 10:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2794 | 2019-05-01 → 2026-12-23 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2101 | 2021-03-24 → 2026-12-23 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3245 | 2018-02-01 → 2026-12-24 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2554 | 2017-01-02 → 2026-12-23 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2547 | 2017-01-03 → 2026-12-23 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3644 | 2017-01-01 → 2026-12-23 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 40 | 40 | 0,9 h | 9,1 h |
| macro.csv | 1 j | 30 | 30 | 0,8 h | 14,4 h |
| peur_avidite.csv | 0 j | 40 | 40 | -23,2 h | -17,1 h |
| financement_kraken.csv | 0 j | 40 | 0 | 0,8 h | 6,7 h |
| financement_deribit.csv | 0 j | 39 | 0 | 0,7 h | 6,7 h |
| btc_jour.csv | 0 j | 40 | 0 | 0,8 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 240, financement_deribit.csv 69, h1_recent.csv 346, h4/btc_h4_2026-11.csv 113, h4/btc_h4_2026-12.csv 3, macro.csv 42, onchain.csv 42.

Écart du contrat perpétuel Kraken au comptant Coinbase (1799 clôtures horaires communes, 2026-10-10 → 2026-12-24) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,74 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
