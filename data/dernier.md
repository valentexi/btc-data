# Dernier relevé BTC (30/12/2026 19:26 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2026-12-29)
- **Bitcoin : 45 047 € (48 029 $)**, EUR/USD 1,0662 (BCE)
- Variation : -1,9 % sur 1 jour, +0,1 % sur 7 jours, -19,9 % sur 30 jours
- 30 derniers jours : plus haut 57 623 € (61 438 $), plus bas 38 255 € (40 788 $)
- Volatilité réalisée sur 30 jours : 88 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 51 105 € (54 488 $) | -11,9 % |
| 200 jours | 63 937 € (68 170 $) | -29,5 % |
| 200 semaines | 64 640 € (68 919 $) | -30,3 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2026-12-30 à 19:26 UTC) : -0,0072 % par 8 h, **négatif : les shorts paient les longs** ; prévision pour l'heure suivante : -0,0114 % (négatif : les shorts paient les longs) ; Deribit : 0,0040 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2026-12-29 : 0,0007 % par 8 h (positif : les longs paient les shorts) ; moyenne sur 7 jours : 0,0012 % (positif : les longs paient les shorts)
- Intérêt ouvert sur le contrat Kraken : 2 597 BTC (relevé du 2026-12-30)
- Volatilité implicite (DVOL) : 60,4 le 2026-12-29
- Options Deribit, rapport puts/calls : 0,79 en positions ouvertes, 0,92 en volume sur 24 h (relevé du 2026-12-30)
- Échéance d'options la plus chargée : 2027-01-29, 85 971 BTC en positions ouvertes, « max pain » à 48 771 € (52 000 $)
- Fear & Greed : 10 le 2026-12-30, 10 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 0,97 le 2026-12-29

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2026-12-29 : +0 sur 10** (structure du prix -2 · positionnement +1 · blockchain +2 · macro -2 · actifs risqués +1). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 12-23 +0, 12-24 +0, 12-25 +1, 12-26 +0, 12-27 +2, 12-28 +2, 12-29 +0
- Règles mécaniques suivies en papier : aucune active (S4 : biais ≤ −5 ; L7 : biais ≥ +5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2026-12-30 12:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2026-12-29 à 45 047 € (48 029 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 64 640 € (68 919 $) | -30,3 % | cassé le 2026-11-14 (46 j), pas repris |
| Moyenne 200 jours | 63 937 € (68 170 $) | -29,5 % | cassé le 2026-11-12 (48 j), pas repris |
| Plus bas des 90 jours précédents | 38 255 € (40 788 $) | +17,8 % | tient |

- **Long de retournement : exclu** (aucun support majeur qui tient à moins de 3 % sous le prix).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : oui ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 5,07 % (2026-12-29)
- Taux américain à 2 ans : 4,85 % (2026-12-29)
- Taux réel à 10 ans : 2,89 % (2026-12-29)
- VIX : 15,6 (2026-12-29)
- Nasdaq-100 : 27 756 points (2026-12-29)
- S&P 500 : 7 393 points (2026-12-29)
- Dollar (DXY) : 106,81 (2026-12-29)
- Brent : 89,4 $ (2026-12-29)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2026-12-29 16:00 | 48 230 $ | 48 295 $ | 47 676 $ | 44 826 € (47 793 $) |
| 2026-12-29 20:00 | 47 793 $ | 48 227 $ | 47 768 $ | 45 047 € (48 029 $) |
| 2026-12-30 00:00 | 48 029 $ | 48 404 $ | 47 826 $ | 44 877 € (47 848 $) |
| 2026-12-30 04:00 | 47 848 $ | 48 826 $ | 47 640 $ | 45 552 € (48 568 $) |
| 2026-12-30 08:00 | 48 568 $ | 48 940 $ | 48 484 $ | 45 607 € (48 626 $) |
| 2026-12-30 12:00 | 48 626 $ | 49 191 $ | 48 481 $ | 45 802 € (48 834 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2026-12-30)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,23 | 0,78 | 61 % | 1,46 | 1,13 |
| IREN | 0,94 | 0,40 | 16 % | 0,93 | 0,94 |
| CleanSpark (CLSK) | 0,87 | 0,42 | 17 % | 1,05 | 1,04 |
| Solana (SOL) | 0,91 | 0,85 | 73 % | 1,11 | 1,05 |
| Microsoft | 0,28 | 0,46 | 21 % | 0,24 | 0,41 |
| Meta | 0,29 | 0,38 | 14 % | 0,21 | 0,17 |
| Amazon | 0,29 | 0,43 | 19 % | 0,18 | 0,29 |
| Monday.com | 0,25 | 0,23 | 5 % | 0,24 | 0,25 |
| Nasdaq-100 | 0,28 | 0,46 | 21 % | 0,22 | 0,23 |
| S&P 500 | 0,21 | 0,50 | 25 % | 0,15 | 0,18 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Relevé complet : toutes les sources sont à jour.**

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2026-12-29 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-12-30 | 0 j | à jour | (BCE) |
| financement | historique | ok | 2026-12-29 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2026-12-30 | 0 j | à jour | (Kraken Futures, Deribit) |
| dvol | historique | ok | 2026-12-29 | 1 j | à jour | (Deribit) |
| peur_avidite | historique | ok | 2026-12-30 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-12-29 | 1 j | à jour | (Trésor américain, CBOE, Yahoo Finance) |
| onchain | différée | ok | 2026-12-29 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2026-12-30 12:00 | 0.14 j | à jour | (Coinbase, heures agrégées) |
| h1_kraken | historique | ok | 2026-12-30 18:00 | 0.02 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | ok | 2026-12-29 | 1 j | à jour | (Deribit) |
| options | instantanée | ok | 2026-12-30 | 0 j | à jour | (Deribit) |
| contrat_kraken | instantanée | ok | 2026-12-30 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers ; frais non lus) |
| actifs | différée | ok | 2026-12-29 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3650 | 2017-01-01 → 2026-12-29 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21899 | 2017-01-01 → 2026-12-30 12:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1799 | 2026-10-16 → 2026-12-30 18:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-10-16 → 2026-12-30 18:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 413 | 2025-11-12 → 2026-12-29 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 3979 | 2026-07-18 → 2026-12-30 19:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2800 | 2019-05-01 → 2026-12-29 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2107 | 2021-03-24 → 2026-12-29 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3251 | 2018-02-01 → 2026-12-30 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2558 | 2017-01-02 → 2026-12-30 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2550 | 2017-01-03 → 2026-12-29 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3650 | 2017-01-01 → 2026-12-29 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 46 | 46 | 0,8 h | 9,1 h |
| macro.csv | 1 j | 33 | 33 | 0,7 h | 14,4 h |
| peur_avidite.csv | 0 j | 46 | 46 | -23,2 h | -17,1 h |
| financement_kraken.csv | 0 j | 46 | 0 | 0,7 h | 6,7 h |
| financement_deribit.csv | 0 j | 45 | 0 | 0,7 h | 6,7 h |
| btc_jour.csv | 0 j | 46 | 0 | 0,7 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 240, financement_deribit.csv 86, h1_recent.csv 346, h4/btc_h4_2026-11.csv 113, h4/btc_h4_2026-12.csv 3, macro.csv 42, onchain.csv 42.

Écart du contrat perpétuel Kraken au comptant Coinbase (1799 clôtures horaires communes, 2026-10-16 → 2026-12-30) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,74 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
