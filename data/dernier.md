# Dernier relevé BTC (09/12/2026 19:31 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2026-12-08)
- **Bitcoin : 43 595 € (47 284 $)**, EUR/USD 1,0846 (BCE)
- Variation : -0,2 % sur 1 jour, -20,7 % sur 7 jours, -36,7 % sur 30 jours
- 30 derniers jours : plus haut 69 611 € (75 500 $), plus bas 37 627 € (40 811 $)
- Volatilité réalisée sur 30 jours : 77 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 62 462 € (67 746 $) | -30,2 % |
| 200 jours | 64 917 € (70 409 $) | -32,8 % |
| 200 semaines | 63 218 € (68 567 $) | -31,0 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2026-12-09 à 19:31 UTC) : -0,0114 % par 8 h, **négatif : les shorts paient les longs** ; prévision pour l'heure suivante : -0,0085 % (négatif : les shorts paient les longs) ; Deribit : -0,0032 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2026-12-08 : 0,0041 % par 8 h (positif : les longs paient les shorts) ; moyenne sur 7 jours : 0,0061 % (positif : les longs paient les shorts)
- Intérêt ouvert sur le contrat Kraken : 2 429 BTC (relevé du 2026-12-09)
- Volatilité implicite (DVOL) : 75,8 le 2026-12-08
- Options Deribit, rapport puts/calls : 0,78 en positions ouvertes, 0,73 en volume sur 24 h (relevé du 2026-12-09)
- Échéance d'options la plus chargée : 2026-12-25, 204 133 BTC en positions ouvertes, « max pain » à 59 008 € (64 000 $)
- Fear & Greed : 5 le 2026-12-09, 12 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 0,92 le 2026-12-08

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2026-12-08 : -3 sur 10** (structure du prix -2 · positionnement +1 · blockchain +1 · macro -2 · actifs risqués -1). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 12-02 -5, 12-03 -5, 12-04 -5, 12-05 -3, 12-06 -3, 12-07 -3, 12-08 -3
- Règles mécaniques suivies en papier : aucune active (S4 : biais ≤ −5 ; L7 : biais ≥ +5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2026-12-09 12:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2026-12-08 à 43 595 € (47 284 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 63 218 € (68 567 $) | -31,0 % | cassé le 2026-11-14 (25 j), pas repris |
| Moyenne 200 jours | 64 917 € (70 409 $) | -32,8 % | cassé le 2026-11-12 (27 j), pas repris |
| Plus bas des 90 jours précédents | 37 627 € (40 811 $) | +15,9 % | repris le 2026-12-05 |

- **Long de retournement : exclu** (aucun support majeur qui tient à moins de 3 % sous le prix).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : oui ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 5,01 % (2026-12-08)
- Taux américain à 2 ans : 4,83 % (2026-12-08)
- Taux réel à 10 ans : 2,88 % (2026-12-08)
- VIX : 21,8 (2026-12-08)
- Nasdaq-100 : 26 691 points (2026-12-08)
- S&P 500 : 7 257 points (2026-12-08)
- Dollar (DXY) : 104,74 (2026-12-08)
- Brent : 90,8 $ (2026-12-08)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2026-12-08 16:00 | 46 336 $ | 47 847 $ | 46 160 $ | 43 938 € (47 655 $) |
| 2026-12-08 20:00 | 47 655 $ | 47 842 $ | 47 180 $ | 43 595 € (47 284 $) |
| 2026-12-09 00:00 | 47 284 $ | 47 800 $ | 46 802 $ | 43 706 € (47 404 $) |
| 2026-12-09 04:00 | 47 402 $ | 48 561 $ | 47 301 $ | 44 467 € (48 229 $) |
| 2026-12-09 08:00 | 48 230 $ | 49 200 $ | 47 962 $ | 44 786 € (48 575 $) |
| 2026-12-09 12:00 | 48 575 $ | 50 898 $ | 48 512 $ | 46 622 € (50 566 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2026-12-09)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Frais : 0,050 % par ordre au marché, 0,020 % par ordre limite (premier palier).
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,36 | 0,79 | 63 % | 1,49 | 1,16 |
| IREN | 1,05 | 0,44 | 20 % | 1,02 | 0,98 |
| CleanSpark (CLSK) | 0,89 | 0,45 | 20 % | 1,11 | 1,09 |
| Solana (SOL) | 1,03 | 0,84 | 70 % | 1,15 | 1,06 |
| Microsoft | 0,29 | 0,49 | 24 % | 0,25 | 0,40 |
| Meta | 0,42 | 0,43 | 18 % | 0,21 | 0,17 |
| Amazon | 0,31 | 0,44 | 19 % | 0,18 | 0,30 |
| Monday.com | 0,16 | 0,13 | 2 % | 0,24 | 0,23 |
| Nasdaq-100 | 0,31 | 0,50 | 25 % | 0,22 | 0,22 |
| S&P 500 | 0,20 | 0,51 | 26 % | 0,15 | 0,16 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Relevé complet : toutes les sources sont à jour.**

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2026-12-08 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-12-09 | 0 j | à jour | (BCE) |
| financement | historique | ok | 2026-12-08 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2026-12-09 | 0 j | à jour | (Kraken Futures, Deribit) |
| dvol | historique | ok | 2026-12-08 | 1 j | à jour | (Deribit) |
| peur_avidite | historique | ok | 2026-12-09 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-12-08 | 1 j | à jour | (Trésor américain, CBOE, Yahoo Finance) |
| onchain | différée | ok | 2026-12-08 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2026-12-09 12:00 | 0.15 j | à jour | (Coinbase, heures agrégées) |
| h1_kraken | historique | ok | 2026-12-09 18:00 | 0.02 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | ok | 2026-12-08 | 1 j | à jour | (Deribit) |
| options | instantanée | ok | 2026-12-09 | 0 j | à jour | (Deribit) |
| contrat_kraken | instantanée | ok | 2026-12-09 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers) |
| actifs | différée | ok | 2026-12-08 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3629 | 2017-01-01 → 2026-12-08 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21773 | 2017-01-01 → 2026-12-09 12:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1799 | 2026-09-25 → 2026-12-09 18:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-09-25 → 2026-12-09 18:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 392 | 2025-11-12 → 2026-12-08 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 3475 | 2026-07-18 → 2026-12-09 19:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2779 | 2019-05-01 → 2026-12-08 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2086 | 2021-03-24 → 2026-12-08 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3230 | 2018-02-01 → 2026-12-09 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2544 | 2017-01-02 → 2026-12-09 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2536 | 2017-01-03 → 2026-12-08 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3629 | 2017-01-01 → 2026-12-08 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 25 | 25 | 1,6 h | 9,1 h |
| macro.csv | 1 j | 19 | 19 | 1,1 h | 14,4 h |
| peur_avidite.csv | 0 j | 25 | 25 | -22,8 h | -17,3 h |
| financement_kraken.csv | 0 j | 25 | 0 | 1,2 h | 6,7 h |
| financement_deribit.csv | 0 j | 24 | 0 | 1,4 h | 6,7 h |
| btc_jour.csv | 0 j | 25 | 0 | 1,2 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 216, financement_deribit.csv 26, h1_recent.csv 339, h4/btc_h4_2026-11.csv 113, macro.csv 42, onchain.csv 3.

Écart du contrat perpétuel Kraken au comptant Coinbase (1799 clôtures horaires communes, 2026-09-25 → 2026-12-09) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,30 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
