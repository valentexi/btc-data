# Dernier relevé BTC (13/12/2026 14:48 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2026-12-12)
- **Bitcoin : 43 999 € (47 606 $)**, EUR/USD 1,0820 (BCE)
- Variation : +1,4 % sur 1 jour, +10,7 % sur 7 jours, -33,3 % sur 30 jours
- 30 derniers jours : plus haut 66 016 € (71 429 $), plus bas 37 697 € (40 788 $)
- Volatilité réalisée sur 30 jours : 84 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 60 070 € (64 996 $) | -26,8 % |
| 200 jours | 64 542 € (69 834 $) | -31,8 % |
| 200 semaines | 63 260 € (68 447 $) | -30,4 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2026-12-13 à 14:47 UTC) : -0,0019 % par 8 h, **négatif : les shorts paient les longs** ; prévision pour l'heure suivante : -0,0020 % (négatif : les shorts paient les longs) ; Deribit : -0,0001 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2026-12-12 : -0,0023 % par 8 h (négatif : les shorts paient les longs) ; moyenne sur 7 jours : -0,0007 % (négatif : les shorts paient les longs)
- Intérêt ouvert sur le contrat Kraken : 2 937 BTC (relevé du 2026-12-13)
- Volatilité implicite (DVOL) : 68,6 le 2026-12-12
- Options Deribit, rapport puts/calls : 0,79 en positions ouvertes, 1,21 en volume sur 24 h (relevé du 2026-12-13)
- Échéance d'options la plus chargée : 2026-12-25, 205 832 BTC en positions ouvertes, « max pain » à 59 150 € (64 000 $)
- Fear & Greed : 7 le 2026-12-13, 8 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 0,93 le 2026-12-12

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2026-12-12 : +1 sur 10** (structure du prix -2 · positionnement +2 · blockchain +2 · macro +0 · actifs risqués -1). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 12-06 -3, 12-07 -3, 12-08 -3, 12-09 -3, 12-10 +0, 12-11 +0, 12-12 +1
- Règles mécaniques suivies en papier : aucune active (S4 : biais ≤ −5 ; L7 : biais ≥ +5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2026-12-13 08:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2026-12-12 à 43 999 € (47 606 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 63 260 € (68 447 $) | -30,4 % | cassé le 2026-11-14 (29 j), pas repris |
| Moyenne 200 jours | 64 542 € (69 834 $) | -31,8 % | cassé le 2026-11-12 (31 j), pas repris |
| Plus bas des 90 jours précédents | 37 697 € (40 788 $) | +16,7 % | repris le 2026-12-05 |

- **Long de retournement : exclu** (aucun support majeur qui tient à moins de 3 % sous le prix).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : oui ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 4,88 % (2026-12-11)
- Taux américain à 2 ans : 4,74 % (2026-12-11)
- Taux réel à 10 ans : 2,79 % (2026-12-11)
- VIX : 23,2 (2026-12-11)
- Nasdaq-100 : 26 313 points (2026-12-11)
- S&P 500 : 7 066 points (2026-12-11)
- Dollar (DXY) : 105,51 (2026-12-11)
- Brent : 83,0 $ (2026-12-11)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2026-12-12 12:00 | 47 646 $ | 48 291 $ | 47 538 $ | 44 441 € (48 085 $) |
| 2026-12-12 16:00 | 48 085 $ | 48 242 $ | 47 625 $ | 44 138 € (47 757 $) |
| 2026-12-12 20:00 | 47 757 $ | 48 148 $ | 47 387 $ | 43 999 € (47 606 $) |
| 2026-12-13 00:00 | 47 606 $ | 48 117 $ | 47 578 $ | 44 308 € (47 942 $) |
| 2026-12-13 04:00 | 47 942 $ | 48 721 $ | 47 882 $ | 44 943 € (48 628 $) |
| 2026-12-13 08:00 | 48 628 $ | 48 628 $ | 47 535 $ | 44 047 € (47 659 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2026-12-13)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,34 | 0,80 | 64 % | 1,48 | 1,15 |
| IREN | 1,00 | 0,44 | 20 % | 1,01 | 0,97 |
| CleanSpark (CLSK) | 0,91 | 0,47 | 22 % | 1,11 | 1,06 |
| Solana (SOL) | 1,00 | 0,85 | 72 % | 1,13 | 1,06 |
| Microsoft | 0,25 | 0,42 | 17 % | 0,24 | 0,41 |
| Meta | 0,35 | 0,39 | 15 % | 0,20 | 0,16 |
| Amazon | 0,28 | 0,43 | 18 % | 0,18 | 0,30 |
| Monday.com | 0,19 | 0,16 | 3 % | 0,24 | 0,26 |
| Nasdaq-100 | 0,30 | 0,51 | 26 % | 0,23 | 0,23 |
| S&P 500 | 0,20 | 0,52 | 27 % | 0,16 | 0,17 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Relevé complet : toutes les sources sont à jour.**

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2026-12-12 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-12-11 | 2 j | à jour | (BCE) |
| financement | historique | ok | 2026-12-12 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2026-12-13 | 0 j | à jour | (Kraken Futures, Deribit) |
| dvol | historique | ok | 2026-12-12 | 1 j | à jour | (Deribit) |
| peur_avidite | historique | ok | 2026-12-13 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-12-11 | 2 j | à jour | (Trésor américain, CBOE, Yahoo Finance) |
| onchain | différée | ok | 2026-12-12 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2026-12-13 08:00 | 0.12 j | à jour | (Coinbase, heures agrégées) |
| h1_kraken | historique | ok | 2026-12-13 13:00 | 0.03 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | ok | 2026-12-12 | 1 j | à jour | (Deribit) |
| options | instantanée | ok | 2026-12-13 | 0 j | à jour | (Deribit) |
| contrat_kraken | instantanée | ok | 2026-12-13 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers ; frais non lus) |
| actifs | différée | ok | 2026-12-12 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3633 | 2017-01-01 → 2026-12-12 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21796 | 2017-01-01 → 2026-12-13 08:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1799 | 2026-09-29 → 2026-12-13 13:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-09-29 → 2026-12-13 13:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 396 | 2025-11-12 → 2026-12-12 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 3566 | 2026-07-18 → 2026-12-13 14:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2783 | 2019-05-01 → 2026-12-12 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2090 | 2021-03-24 → 2026-12-12 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3234 | 2018-02-01 → 2026-12-13 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2546 | 2017-01-02 → 2026-12-11 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2539 | 2017-01-03 → 2026-12-11 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3633 | 2017-01-01 → 2026-12-12 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 29 | 29 | 1,1 h | 9,1 h |
| macro.csv | 1 j | 22 | 22 | 0,8 h | 14,4 h |
| peur_avidite.csv | 0 j | 29 | 29 | -23,2 h | -17,3 h |
| financement_kraken.csv | 0 j | 29 | 0 | 0,8 h | 6,7 h |
| financement_deribit.csv | 0 j | 28 | 0 | 1,0 h | 6,7 h |
| btc_jour.csv | 0 j | 29 | 0 | 0,8 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 240, financement_deribit.csv 38, h1_recent.csv 343, h4/btc_h4_2026-11.csv 113, h4/btc_h4_2026-12.csv 2, macro.csv 42, onchain.csv 3.

Écart du contrat perpétuel Kraken au comptant Coinbase (1799 clôtures horaires communes, 2026-09-29 → 2026-12-13) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,30 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
