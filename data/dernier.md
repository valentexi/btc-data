# Dernier relevé BTC (19/12/2026 17:08 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2026-12-18)
- **Bitcoin : 42 691 € (45 697 $)**, EUR/USD 1,0704 (BCE)
- Variation : +2,1 % sur 1 jour, -2,6 % sur 7 jours, -27,4 % sur 30 jours
- 30 derniers jours : plus haut 60 277 € (64 520 $), plus bas 38 105 € (40 788 $)
- Volatilité réalisée sur 30 jours : 83 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 56 822 € (60 822 $) | -24,9 % |
| 200 jours | 64 457 € (68 995 $) | -33,8 % |
| 200 semaines | 64 085 € (68 596 $) | -33,4 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2026-12-19 à 17:08 UTC) : 0,0168 % par 8 h, **positif : les longs paient les shorts** ; prévision pour l'heure suivante : 0,0238 % (positif : les longs paient les shorts) ; Deribit : 0,0010 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2026-12-18 : 0,0019 % par 8 h (positif : les longs paient les shorts) ; moyenne sur 7 jours : -0,0014 % (négatif : les shorts paient les longs)
- Intérêt ouvert sur le contrat Kraken : 2 620 BTC (relevé du 2026-12-19)
- Volatilité implicite (DVOL) : 65,6 le 2026-12-18
- Options Deribit, rapport puts/calls : 0,79 en positions ouvertes, 0,79 en volume sur 24 h (relevé du 2026-12-19)
- Échéance d'options la plus chargée : 2026-12-25, 210 394 BTC en positions ouvertes, « max pain » à 56 988 € (61 000 $)
- Fear & Greed : 12 le 2026-12-19, 7 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 0,92 le 2026-12-18

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2026-12-18 : +0 sur 10** (structure du prix -2 · positionnement +1 · blockchain +2 · macro -2 · actifs risqués +1). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 12-12 +1, 12-13 +1, 12-14 +1, 12-15 +1, 12-16 +0, 12-17 +1, 12-18 +0
- Règles mécaniques suivies en papier : aucune active (S4 : biais ≤ −5 ; L7 : biais ≥ +5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2026-12-19 12:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2026-12-18 à 42 691 € (45 697 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 64 085 € (68 596 $) | -33,4 % | cassé le 2026-11-14 (35 j), pas repris |
| Moyenne 200 jours | 64 457 € (68 995 $) | -33,8 % | cassé le 2026-11-12 (37 j), pas repris |
| Plus bas des 90 jours précédents | 38 105 € (40 788 $) | +12,0 % | tient |

- **Long de retournement : exclu** (aucun support majeur qui tient à moins de 3 % sous le prix).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : non ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 4,98 % (2026-12-18)
- Taux américain à 2 ans : 4,81 % (2026-12-18)
- Taux réel à 10 ans : 2,84 % (2026-12-18)
- VIX : 17,4 (2026-12-18)
- Nasdaq-100 : 27 827 points (2026-12-18)
- S&P 500 : 7 301 points (2026-12-18)
- Dollar (DXY) : 106,29 (2026-12-18)
- Brent : 90,0 $ (2026-12-18)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2026-12-18 16:00 | 45 318 $ | 45 958 $ | 45 000 $ | 42 729 € (45 738 $) |
| 2026-12-18 20:00 | 45 738 $ | 46 178 $ | 45 412 $ | 42 691 € (45 697 $) |
| 2026-12-19 00:00 | 45 697 $ | 47 240 $ | 45 667 $ | 43 810 € (46 894 $) |
| 2026-12-19 04:00 | 46 894 $ | 47 339 $ | 46 751 $ | 44 109 € (47 214 $) |
| 2026-12-19 08:00 | 47 214 $ | 47 438 $ | 46 821 $ | 44 089 € (47 193 $) |
| 2026-12-19 12:00 | 47 193 $ | 47 433 $ | 47 001 $ | 44 109 € (47 214 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2026-12-19)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,26 | 0,78 | 61 % | 1,48 | 1,14 |
| IREN | 1,01 | 0,43 | 18 % | 0,99 | 0,94 |
| CleanSpark (CLSK) | 0,94 | 0,45 | 20 % | 1,10 | 1,03 |
| Solana (SOL) | 0,94 | 0,84 | 71 % | 1,13 | 1,05 |
| Microsoft | 0,29 | 0,46 | 22 % | 0,24 | 0,42 |
| Meta | 0,42 | 0,44 | 19 % | 0,21 | 0,18 |
| Amazon | 0,31 | 0,45 | 20 % | 0,19 | 0,30 |
| Monday.com | 0,23 | 0,21 | 4 % | 0,23 | 0,25 |
| Nasdaq-100 | 0,34 | 0,53 | 28 % | 0,23 | 0,23 |
| S&P 500 | 0,23 | 0,55 | 30 % | 0,16 | 0,18 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Relevé complet : toutes les sources sont à jour.**

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2026-12-18 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-12-18 | 1 j | à jour | (BCE) |
| financement | historique | ok | 2026-12-18 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2026-12-19 | 0 j | à jour | (Kraken Futures, Deribit) |
| dvol | historique | ok | 2026-12-18 | 1 j | à jour | (Deribit) |
| peur_avidite | historique | ok | 2026-12-19 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-12-18 | 1 j | à jour | (Trésor américain, CBOE, Yahoo Finance) |
| onchain | différée | ok | 2026-12-18 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2026-12-19 12:00 | 0.05 j | à jour | (secours Kraken ; interrompu au 2026-12-17 : HTTP 503 sur https://api.exchange.coinbase.com/products/BTC-USD/candles) |
| h1_kraken | historique | ok | 2026-12-19 16:00 | 0.01 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | ok | 2026-12-18 | 1 j | à jour | (Deribit) |
| options | instantanée | ok | 2026-12-19 | 0 j | à jour | (Deribit) |
| contrat_kraken | instantanée | ok | 2026-12-19 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers ; frais non lus) |
| actifs | différée | ok | 2026-12-18 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3639 | 2017-01-01 → 2026-12-18 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21833 | 2017-01-01 → 2026-12-19 12:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1799 | 2026-10-05 → 2026-12-19 16:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-10-05 → 2026-12-19 15:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 402 | 2025-11-12 → 2026-12-18 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 3713 | 2026-07-18 → 2026-12-19 17:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2789 | 2019-05-01 → 2026-12-18 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2096 | 2021-03-24 → 2026-12-18 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3240 | 2018-02-01 → 2026-12-19 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2551 | 2017-01-02 → 2026-12-18 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2544 | 2017-01-03 → 2026-12-18 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3639 | 2017-01-01 → 2026-12-18 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 35 | 35 | 1,0 h | 9,1 h |
| macro.csv | 1 j | 27 | 27 | 0,8 h | 14,4 h |
| peur_avidite.csv | 0 j | 35 | 35 | -23,2 h | -17,1 h |
| financement_kraken.csv | 0 j | 35 | 0 | 0,8 h | 6,7 h |
| financement_deribit.csv | 0 j | 34 | 0 | 0,8 h | 6,7 h |
| btc_jour.csv | 0 j | 35 | 0 | 0,8 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 240, financement_deribit.csv 55, h1_recent.csv 343, h4/btc_h4_2026-11.csv 113, h4/btc_h4_2026-12.csv 2, macro.csv 42, onchain.csv 15.

Écart du contrat perpétuel Kraken au comptant Coinbase (1798 clôtures horaires communes, 2026-10-05 → 2026-12-19) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,30 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
