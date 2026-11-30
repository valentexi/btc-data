# Dernier relevé BTC (30/11/2026 16:16 UTC)

Produit automatiquement par `collecte.py`. Clôtures quotidiennes à minuit UTC (1 h à Paris en hiver).

## Prix (clôture du 2026-11-29)
- **Bitcoin : 54 704 € (59 939 $)**, EUR/USD 1,0957 (BCE)
- Variation : +1,1 % sur 1 jour, -2,0 % sur 7 jours, -22,3 % sur 30 jours
- 30 derniers jours : plus haut 74 045 € (81 131 $), plus bas 50 298 € (55 111 $)
- Volatilité réalisée sur 30 jours : 46 % par an

## Moyennes mobiles
| Moyenne | Niveau | Écart du prix |
|---|---|---|
| 50 jours | 66 915 € (73 319 $) | -18,2 % |
| 200 jours | 65 352 € (71 606 $) | -16,3 % |
| 200 semaines | 62 379 € (68 349 $) | -12,3 % |

## Dérivés et sentiment
- **Financement Kraken en direct** (relevé le 2026-11-30 à 16:16 UTC) : 0,0024 % par 8 h, **positif : les longs paient les shorts** ; prévision pour l'heure suivante : 0,0072 % (positif : les longs paient les shorts) ; Deribit : -0,0000 %. C'est ce chiffre qui compte pour les conditions éliminatoires.
- Financement Kraken, moyenne de la journée du 2026-11-29 : 0,0060 % par 8 h (positif : les longs paient les shorts) ; moyenne sur 7 jours : 0,0042 % (positif : les longs paient les shorts)
- Intérêt ouvert sur le contrat Kraken : 2 241 BTC (relevé du 2026-11-30)
- Volatilité implicite (DVOL) : 53,7 le 2026-11-29
- Options Deribit, rapport puts/calls : 0,81 en positions ouvertes, 1,13 en volume sur 24 h (relevé du 2026-11-30)
- Échéance d'options la plus chargée : 2026-12-25, 168 886 BTC en positions ouvertes, « max pain » à 63 886 € (70 000 $)
- Fear & Greed : 19 le 2026-11-30, 11 sept jours plus tôt
- MVRV (prix divisé par le prix de revient moyen du réseau) : 1,13 le 2026-11-29

## Lecture mécanique (règles fixes de la méthode, sans jugement)
- **Biais mécanique à la clôture du 2026-11-29 : -3 sur 10** (structure du prix -2 · positionnement +1 · blockchain -1 · macro +0 · actifs risqués -1). Cinq familles sur sept, seuils fixes ; sans avantage démontré au backtest.
- Sept derniers jours : 11-23 -3, 11-24 -3, 11-25 -3, 11-26 -3, 11-27 -4, 11-28 -2, 11-29 -3
- Règles mécaniques suivies en papier : aucune active (S4 : biais ≤ −5 ; L7 : biais ≥ +5). Quand une règle est active, son plan est inscrit d'office dans `papier/plans_regles.csv` (signaux suivis depuis la clôture du 2026-11-15, une position à la fois par règle).
- Règle CL (long sur cassure en clôture du plus haut des 20 jours, suivie en papier depuis le 2026-11-28) : pas de signal à cette clôture.
- **Régime de marché (bougie de 4 h du 2026-11-30 12:00 UTC) : baissier agité** (tendance : clôture de la veille face à la moyenne 200 jours ; volatilité : ATR de 4 h face à sa médiane des 180 jours). Ce qu'ont donné les règles dans chaque régime : `rapport/backtest.md`, « Résultats par régime de marché ».

Supports majeurs (définition de la méthode), clôture du 2026-11-29 à 54 704 € (59 939 $) :

| Support | Niveau | Écart de la clôture | État en clôture journalière |
|---|---|---|---|
| Moyenne 200 semaines | 62 379 € (68 349 $) | -12,3 % | cassé le 2026-11-14 (16 j), pas repris |
| Moyenne 200 jours | 65 352 € (71 606 $) | -16,3 % | cassé le 2026-11-12 (18 j), pas repris |
| Plus bas des 90 jours précédents | 50 298 € (55 111 $) | +8,8 % | repris le 2026-11-21 |

- **Long de retournement : exclu** (aucun support majeur qui tient à moins de 3 % sous le prix).
- **Condition éliminatoire du short (support, financement, peur) : inactive** (posé sur un support majeur : non ; financement en direct négatif : non ; peur extrême (≤ 20) : oui).

## Macro (dernières clôtures connues)
- Taux américain à 10 ans : 4,94 % (2026-11-27)
- Taux américain à 2 ans : 4,69 % (2026-11-27)
- Taux réel à 10 ans : 2,79 % (2026-11-27)
- VIX : 23,8 (2026-11-27)
- Nasdaq-100 : 26 726 points (2026-11-27)
- S&P 500 : 7 297 points (2026-11-27)
- Dollar (DXY) : 104,01 (2026-11-27)
- Brent : 90,6 $ (2026-11-29)

## Six dernières bougies de 4 heures terminées (heure de début, UTC ; Paris = UTC + 1 h en hiver)
| Début (UTC) | Ouverture | Plus haut | Plus bas | Clôture |
|---|---|---|---|---|
| 2026-11-29 16:00 | 59 913 $ | 60 928 $ | 59 755 $ | 55 117 € (60 392 $) |
| 2026-11-29 20:00 | 60 392 $ | 60 481 $ | 58 694 $ | 54 704 € (59 939 $) |
| 2026-11-30 00:00 | 59 939 $ | 60 572 $ | 59 561 $ | 55 087 € (60 358 $) |
| 2026-11-30 04:00 | 60 358 $ | 60 551 $ | 59 417 $ | 54 414 € (59 621 $) |
| 2026-11-30 08:00 | 59 621 $ | 59 773 $ | 59 152 $ | 54 117 € (59 297 $) |
| 2026-11-30 12:00 | 59 295 $ | 59 848 $ | 58 374 $ | 53 677 € (58 813 $) |

## Contrat perpétuel Kraken PF_XBTUSD (barème lu le 2026-11-30)
- Marge initiale 10,0 %, marge de maintenance 5,0 %, levier maximum x10.
- Frais : 0,050 % par ordre au marché, 0,020 % par ordre limite (premier palier).
- Liquidation estimée en marge isolée : long = entrée × (1 − 1/levier) ÷ 0,950 ; short = entrée × (1 + 1/levier) ÷ 1,050. Toujours comparer au prix de liquidation affiché par Kraken avant de valider un ordre.
- Kraken applique la marge **croisée par défaut** : choisir « isolée » avant d'ouvrir une position.

## Liens avec le Bitcoin (bêta : variation de l'actif quand le BTC bouge de 1 %)
| Actif | Bêta 90 jours | Corrélation 90 jours | Part expliquée par le BTC | Bêta 1 an | Bêta 1 an, jours de baisse du BTC |
|---|---|---|---|---|---|
| Strategy (MSTR) | 1,92 | 0,84 | 71 % | 1,57 | 1,29 |
| IREN | 1,66 | 0,54 | 29 % | 1,05 | 1,19 |
| CleanSpark (CLSK) | 1,33 | 0,51 | 26 % | 1,20 | 1,35 |
| Solana (SOL) | 1,24 | 0,87 | 75 % | 1,23 | 1,21 |
| Microsoft | 0,34 | 0,47 | 22 % | 0,24 | 0,45 |
| Meta | 0,60 | 0,47 | 22 % | 0,21 | 0,20 |
| Amazon | 0,44 | 0,48 | 23 % | 0,19 | 0,35 |
| Monday.com | 0,23 | 0,14 | 2 % | 0,23 | 0,21 |
| Nasdaq-100 | 0,51 | 0,64 | 41 % | 0,24 | 0,27 |
| S&P 500 | 0,33 | 0,64 | 41 % | 0,17 | 0,20 |

Lecture : 100 € d'un actif de bêta 1,5 pèsent comme 150 € de Bitcoin. Un ETF Nasdaq à levier x2 pèse environ deux fois le bêta du Nasdaq-100. La « part expliquée » dit quelle fraction des mouvements de l'actif vient du BTC : le reste n'est pas couvert par un short BTC.

## État et fraîcheur des sources
**Relevé complet : toutes les sources sont à jour.**

| Source | Nature | Lancement | Dernière donnée | Âge | Fraîcheur | Remarque |
|---|---|---|---|---|---|---|
| prix | historique | ok | 2026-11-29 | 1 j | à jour | (Coinbase) |
| eurusd | différée | ok | 2026-11-30 | 0 j | à jour | (BCE) |
| financement | historique | ok | 2026-11-29 | 1 j | à jour | (Kraken Futures) |
| derives | instantanée | ok | 2026-11-30 | 0 j | à jour | (Kraken Futures, Deribit) |
| dvol | historique | ok | 2026-11-29 | 1 j | à jour | (Deribit) |
| peur_avidite | historique | ok | 2026-11-30 | 0 j | à jour | (alternative.me) |
| macro | différée | ok | 2026-11-29 | 1 j | à jour | (Trésor américain, CBOE, Yahoo Finance) |
| onchain | différée | ok | 2026-11-29 | 1 j | à jour | (Coin Metrics, non disponibles : cap_realisee_usd) |
| h4 | historique | ok | 2026-11-30 12:00 | 0.01 j | à jour | (Coinbase, heures agrégées) |
| h1_kraken | historique | ok | 2026-11-30 15:00 | 0.01 j | à jour | (Kraken Futures, contrat PF_XBTUSD) |
| financement_deribit | historique | ok | 2026-11-29 | 1 j | à jour | (Deribit) |
| options | instantanée | ok | 2026-11-30 | 0 j | à jour | (Deribit) |
| contrat_kraken | instantanée | ok | 2026-11-30 | 0 j | à jour | (Kraken Futures, barème Europe, particuliers) |
| actifs | différée | ok | 2026-11-29 | 1 j | à jour | (Yahoo Finance) |

## Qualité des données
Aucune anomalie bloquante. 3 fichier(s) à vérifier (trous anciens ou sauts inhabituels).

| Fichier | Lignes | Période | Doublons | Trous (récents) | Bougies incohérentes | Sauts | Hors bornes | Verdict |
|---|---|---|---|---|---|---|---|---|
| prix | 3620 | 2017-01-01 → 2026-11-29 | 0 | 0 (0) | 0 |  |  | ok |
| h4 | 21719 | 2017-01-01 → 2026-11-30 12:00 | 0 | 5 (0) | 0 | 2017-09-15 12:00 (+27%) |  | à vérifier |
| h1_kraken | 1797 | 2026-09-16 → 2026-11-30 15:00 | 0 | 0 (0) | 0 |  |  | ok |
| h1_coinbase | 1799 | 2026-09-16 → 2026-11-30 15:00 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken | 383 | 2025-11-12 → 2026-11-29 | 0 | 0 (0) | 0 |  |  | ok |
| financement_kraken_h | 3256 | 2026-07-18 → 2026-11-30 16:00 | 0 | 1 (0) | 0 |  |  | à vérifier |
| financement_deribit | 2770 | 2019-05-01 → 2026-11-29 | 0 | 0 (0) | 0 |  |  | ok |
| dvol | 2077 | 2021-03-24 → 2026-11-29 | 0 | 0 (0) | 0 |  |  | ok |
| peur_avidite | 3221 | 2018-02-01 → 2026-11-30 | 0 | 4 (0) | 0 |  |  | à vérifier |
| eurusd | 2537 | 2017-01-02 → 2026-11-30 | 0 | 0 (0) | 0 |  |  | ok |
| macro | 2528 | 2017-01-03 → 2026-11-29 | 0 | 0 (0) | 0 |  |  | ok |
| onchain | 3620 | 2017-01-01 → 2026-11-29 | 0 | 0 (0) | 0 |  |  | ok |

Disponibilité au moment du signal (décision à 0 h UTC le lendemain de la clôture, plus le retard supposé par le backtest). Heure de première collecte = borne haute de la publication : « confirmée » si la ligne a été vue avant l'heure de décision.

| Fichier | Retard supposé | Lignes mesurées | Confirmées | Délai médian après la fin du jour | Délai max |
|---|---|---|---|---|---|
| onchain.csv | 1 j | 16 | 16 | 2,5 h | 9,1 h |
| macro.csv | 1 j | 11 | 11 | 1,2 h | 14,4 h |
| peur_avidite.csv | 0 j | 16 | 16 | -22,1 h | -17,3 h |
| financement_kraken.csv | 0 j | 16 | 0 | 1,9 h | 6,7 h |
| financement_deribit.csv | 0 j | 15 | 0 | 2,2 h | 6,7 h |
| btc_jour.csv | 0 j | 16 | 0 | 1,9 h | 6,7 h |

Retard 0 non confirmé : prix de clôture et financement se forment jusqu'à la clôture même (le prix de clôture est la base de la décision ; le financement est fixé heure par heure). Le robot ne passant jamais à 0 h pile, cette méthode ne peut pas les confirmer : c'est une limite de la mesure, pas une fuite démontrée.

Valeurs passées révisées par une source depuis le 29 nov. 2026 (détail : `data/revisions.csv`) : btc_jour.csv 120, financement_deribit.csv 3, h1_recent.csv 269, h4/btc_h4_2026-11.csv 90.

Écart du contrat perpétuel Kraken au comptant Coinbase (1797 clôtures horaires communes, 2026-09-16 → 2026-11-30) : en moyenne 0,01 %, écart absolu médian 0,01 %, 95 % des heures sous 0,04 %, au plus 0,30 %. Le backtest rejoue Coinbase, le papier Kraken : un écart du même ordre que le glissement (0,10 %) ne change pas les conclusions ; un écart nettement plus grand les rendrait moins transposables.

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable). À relever par recherche web ; à défaut, la famille concernée est notée sur ce qui reste, sans jamais dépasser 0 dans le sens du trade envisagé.

Voir aussi : `rapport/backtest.md` (ce que les règles ont donné sur le passé) et `rapport/papier.md` (suivi des plans en mode papier).
