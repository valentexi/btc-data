# Dernier relevé BTC (17/12/2026 06:43 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2026-12-16)
- **Bitcoin : 41 090 € (43 982 $)**, EUR/USD 1,0704 (BCE)
- Variation : -0,6 % sur 1 jour, -12,8 % sur 7 jours, -32,1 % sur 30 jours
- 30 derniers jours : plus haut 61 083 € (65 383 $), plus bas 38 105 € (40 788 $)
- Volatilité réalisée sur 30 jours : 82 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 58 103 € (62 193 $) | -29,3 % |
| 200 jours | 64 711 € (69 267 $) | -36,5 % |
| 200 semaines | 64 421 € (68 956 $) | -36,2 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2026-12-17 à 06:43 UTC) : -0,0080 % par 8 h, **négatif : les shorts paient les longs** ; prévision pour l'heure suivante : -0,0061 % (négatif : les shorts paient les longs) ; Deribit : 0,0014 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2026-12-16 : -0,0017 % par 8 h (négatif : les shorts paient les longs) ; moyenne sur 7 jours : -0,0029 % (négatif : les shorts paient les longs)
- Intérêt ouvert sur le contrat Kraken : 3 178 BTC (relevé du 2026-12-17)
- Volatilité implicite (DVOL) : 74,0 le 2026-12-16
- Options Deribit, rapport puts/calls : 0,81 en positions ouvertes, 1,04 en volume sur 24 h (relevé du 2026-12-17)
- Échéance d'options la plus chargée : 2026-12-25, 211 351 BTC en positions ouvertes, « max pain » à 57 922 € (62 000 $)
- Fear & Greed : 8 le 2026-12-17, 5 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 0,87 le 2026-12-16

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2026-12-16 : +0 sur 10** (structure du prix -2 · positionnement +2 · blockchain +2 · macro +0 · actifs risqués -2). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 12-10 +0, 12-11 +0, 12-12 +1, 12-13 +1, 12-14 +1, 12-15 +1, 12-16 +0
- Règles mécaniques suivies en papier : aucune active (S4 : biais ≤ −5 ; L7 : biais ≥ +5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2026-12-17 00:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2026-12-16 à 41 090 € (43 982 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 64 421 € (68 956 $) | -36,2 % | cassé le 2026-11-14 (33 j), pas repris |
| Moyenne 200 jours | 64 711 € (69 267 $) | -36,5 % | cassé le 2026-11-12 (35 j), pas repris |
| Plus bas des 90 jours précédents | 38 105 € (40 788 $) | +7,8 % | tient |

- **Long de retournement : exclu** (aucun support majeur qui tient à moins de 3 % sous le prix).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : oui ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 4,90 % (2026-12-16)
- Taux américain à 2 ans : 4,71 % (2026-12-16)
- Taux réel à 10 ans : 2,81 % (2026-12-16)
- VIX : 23,8 (2026-12-16)
- Nasdaq-100 : 26 253 points (2026-12-16)
- S&P 500 : 6 974 points (2026-12-16)
- Dollar (DXY) : 106,62 (2026-12-16)
- Brent : 86,2 $ (2026-12-16)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2026-12-16 04:00 | 44 769 $ | 45 192 $ | 43 863 $ | 41 583 € (44 510 $) |
| 2026-12-16 08:00 | 44 510 $ | 44 537 $ | 43 360 $ | 41 027 € (43 915 $) |
| 2026-12-16 12:00 | 43 915 $ | 44 394 $ | 42 603 $ | 39 979 € (42 794 $) |
| 2026-12-16 16:00 | 42 794 $ | 43 817 $ | 42 450 $ | 40 849 € (43 725 $) |
| 2026-12-16 20:00 | 43 725 $ | 44 232 $ | 43 643 $ | 41 090 € (43 982 $) |
| 2026-12-17 00:00 | 43 982 $ | 45 332 $ | 43 811 $ | 42 082 € (45 045 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2026-12-17)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,33 | 0,80 | 64 % | 1,48 | 1,13 |
| IREN | 0,99 | 0,43 | 19 % | 0,98 | 0,94 |
| CleanSpark (CLSK) | 0,91 | 0,46 | 21 % | 1,08 | 1,03 |
| Solana (SOL) | 0,98 | 0,84 | 71 % | 1,13 | 1,05 |
| Microsoft | 0,25 | 0,42 | 18 % | 0,24 | 0,42 |
| Meta | 0,36 | 0,39 | 15 % | 0,21 | 0,18 |
| Amazon | 0,29 | 0,44 | 19 % | 0,18 | 0,30 |
| Monday.com | 0,15 | 0,14 | 2 % | 0,23 | 0,25 |
| Nasdaq-100 | 0,31 | 0,52 | 27 % | 0,23 | 0,23 |
| S&P 500 | 0,21 | 0,53 | 28 % | 0,16 | 0,18 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Relevé complet : toutes les sources sont à jour.**

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2026-12-16 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-12-16 | 1 j | à jour | (BCE) |
| financement | historique | ok | 2026-12-16 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2026-12-17 | 0 j | à jour | (Kraken Futures, Deribit) |
| dvol | historique | ok | 2026-12-16 | 1 j | à jour | (Deribit) |
| peur_avidite | historique | ok | 2026-12-17 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-12-16 | 1 j | à jour | (Trésor américain, CBOE, Yahoo Finance) |
| onchain | différée | ok | 2026-12-16 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2026-12-17 00:00 | 0.11 j | à jour | (Coinbase, heures agrégées) |
| h1_kraken | historique | ok | 2026-12-17 05:00 | 0.03 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | ok | 2026-12-16 | 1 j | à jour | (Deribit) |
| options | instantanée | ok | 2026-12-17 | 0 j | à jour | (Deribit) |
| contrat_kraken | instantanée | ok | 2026-12-17 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers ; frais non lus) |
| actifs | différée | ok | 2026-12-16 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3637 | 2017-01-01 → 2026-12-16 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21818 | 2017-01-01 → 2026-12-17 00:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1799 | 2026-10-03 → 2026-12-17 05:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-10-03 → 2026-12-17 05:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 400 | 2025-11-12 → 2026-12-16 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 3654 | 2026-07-18 → 2026-12-17 06:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2787 | 2019-05-01 → 2026-12-16 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2094 | 2021-03-24 → 2026-12-16 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3238 | 2018-02-01 → 2026-12-17 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2549 | 2017-01-02 → 2026-12-16 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2542 | 2017-01-03 → 2026-12-16 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3637 | 2017-01-01 → 2026-12-16 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 33 | 33 | 1,0 h | 9,1 h |
| macro.csv | 1 j | 25 | 25 | 0,8 h | 14,4 h |
| peur_avidite.csv | 0 j | 33 | 33 | -23,2 h | -17,3 h |
| financement_kraken.csv | 0 j | 33 | 0 | 0,8 h | 6,7 h |
| financement_deribit.csv | 0 j | 32 | 0 | 0,8 h | 6,7 h |
| btc_jour.csv | 0 j | 33 | 0 | 0,8 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 240, financement_deribit.csv 50, h1_recent.csv 343, h4/btc_h4_2026-11.csv 113, h4/btc_h4_2026-12.csv 2, macro.csv 42, onchain.csv 3.

Écart du contrat perpétuel Kraken au comptant Coinbase (1799 clôtures horaires communes, 2026-10-03 → 2026-12-17) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,30 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
