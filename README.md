# btc-data

Collecte de données sur le Bitcoin, backtest de règles long et short, et suivi de plans en mode papier.
Outil d'analyse uniquement : **aucun ordre n'est passé**, aucune clé d'API, aucune donnée personnelle.

## Ce que fait le dépôt
GitHub Actions lance les scripts tout seul :

| Quand (UTC) | Quoi |
|---|---|
| 4 h 47 chaque jour | Relevé complet (`collecte.py`), suivi papier (`papier.py`), backtest (`backtest.py`) |
| Toutes les heures, à la minute 12 | Relevé, suivi papier et alertes. GitHub ne garantit pas ses horaires : en pratique un passage toutes les 3 à 9 heures (mesuré du 16 au 20 nov. 2026). Sans conséquence sur les résultats papier : bougies et financement horaires sont rattrapés à chaque passage ; le backtest est rattrapé s'il a plus de 26 heures |
| À la main, case « test_alerte » | Envoie une alerte de test (issue ouverte puis fermée) pour vérifier la notification sur le téléphone |
| À chaque modification du code ou de `papier/plans.csv` | Tests, puis tout le reste |

## Où regarder
| Fichier | Contenu |
|---|---|
| `data/dernier.md` | Relevé du moment : prix en euros (dollars entre parenthèses), moyennes mobiles, bougies de 4 heures, financement, options, macro, contrat Kraken, bêtas, fraîcheur de chaque source |
| `rapport/backtest.md` | Ce que les règles et les configurations ont donné sur le passé, avec intervalles de confiance |
| `rapport/papier.md` | Suivi des plans en mode papier, comparé à des stratégies de référence |
| `data/etat.json` | État et fraîcheur de chaque source au dernier lancement |
| Onglet **Issues** | Alertes : plans déclenchés, sorties, anomalies du registre |

## Qualité des données
`qualite.py` contrôle à chaque relevé chaque fichier enregistré : dates en double ou dans le désordre, trous,
bougies incohérentes, sauts anormaux, valeurs hors bornes, et l'écart entre le perpétuel Kraken et le comptant
Coinbase. Rien n'est corrigé ni remplacé : le résultat est dans `data/etat.json` (clé `qualite`) et dans la section
« Qualité des données » de `data/dernier.md`. À la main : `python qualite.py`.

## Données collectées
| Fichier | Source | Nature |
|---|---|---|
| `btc_jour.csv` | Coinbase (secours : Kraken) | Clôtures journalières depuis 2017 |
| `h4/btc_h4_AAAA-MM.csv` | Coinbase, heures agrégées (secours : Kraken) | Bougies de 4 heures depuis 2017 |
| `eurusd.csv` | Banque centrale européenne | Taux de référence, différé |
| `financement_kraken.csv` | Kraken Futures | Financement réel du contrat perpétuel, un an glissant puis cumulé |
| `financement_kraken_h.csv` | Kraken Futures | Financement heure par heure depuis le 18 juil. 2026, cumulé (conditions des plans, financement du mode papier) |
| `financement_deribit.csv` | Deribit | Financement réel du contrat perpétuel depuis 2019 |
| `derives_instantane.csv` | Kraken Futures, Deribit | Relevé instantané : intérêt ouvert, financement, options (puts/calls, échéance principale) |
| `kraken_contrat.csv` | Kraken Futures | Marges, levier maximum et frais réels du contrat PF_XBTUSD |
| `dvol.csv` | Deribit | Volatilité implicite depuis 2021 |
| `peur_avidite.csv` | alternative.me | Fear & Greed depuis 2018 |
| `macro.csv` | Trésor américain, CBOE, Yahoo Finance | Taux, VIX, Nasdaq-100, S&P 500, DXY, Brent |
| `onchain.csv` | Coin Metrics, offre gratuite | MVRV, plateformes, activité |
| `actifs.csv`, `betas.csv` | Yahoo Finance | Panier d'actifs liés au Bitcoin et leurs bêtas |

Non collecté : flux des ETF Bitcoin et liquidations (aucune source gratuite fiable).

## Règles du backtest
- Règles et paramètres fixés à l'avance, rien n'est optimisé sur le passé.
- Signal à la clôture d'une bougie, entrée à l'ouverture de la suivante, sorties suivies en 4 heures.
- Données disponibles seulement : à la clôture de 0 h UTC, on-chain (Coin Metrics) et macro sont pris à la veille,
  car publiés après minuit (délai mesuré sur l'historique du dépôt, voir `RETARD_JOURS` dans `backtest.py`).
  Corrigé le 28 nov. 2026 : avant, le backtest lisait la valeur du jour même, ce qui flattait S4 (+0,24 R par trade
  au lieu de +0,07 R).
- Stop et objectif dans la même bougie : on compte le stop.
- Frais et glissement déduits. Financement réel quand il existe, jamais supposé : un jour de moins de 24 taux
  horaires est inconnu ; une bougie où la position n'est présente qu'en partie compte le financement s'il est payé,
  jamais s'il est reçu (depuis le 30 nov. 2026).
- Trades regroupés par épisodes ; intervalles de confiance par bootstrap de blocs.
- Deux moitiés d'historique, puis sélection année par année : tests **pseudo** hors échantillon. Les règles et leurs
  paramètres ont été conçus en 2026 en voyant tout l'historique ; seul le mode papier est hors échantillon.
- Sensibilité à la largeur du stop (depuis le 28 nov. 2026) : chaque configuration 4 h est rejouée avec un stop à
  0,5 à 3 fois l'ATR de 4 heures, mêmes signaux et objectifs en R. On cherche un plateau (3 largeurs voisines encore
  positives avec coûts dégradés), jamais la meilleure case.
- Régimes de marché (depuis le 28 nov. 2026) : tendance (clôture de la veille face à la moyenne 200 jours) ×
  volatilité (ATR de 4 h face à sa médiane des 180 jours), connus à la clôture du signal. Chaque règle est
  détaillée par régime, avec une référence sans signal par régime ; le régime actuel est dans `data/dernier.md`.
- Test global contre les tests multiples (depuis le 28 nov. 2026) : toutes les règles du rapport, grille de
  sensibilité comprise, sont testées ensemble (Reality Check de White, SPA de Hansen, bootstrap stationnaire par
  blocs de 20 jours), filtres de régime compris. Tant que la meilleure ne bat pas le hasard (SPA, p ≥ 0,05), le rapport l'écrit en tête :
  « AUCUNE STRATÉGIE N'A DÉMONTRÉ D'AVANTAGE EXPLOITABLE ».
- Un backtest ne valide rien : au mieux, il désigne un candidat à confirmer en mode papier.

## Gestion du risque
`risque.py` (section « Gestion du risque » de `rapport/backtest.md`) simule, pour chaque stratégie suivie en papier,
un risque fixe de 0,5 %, 1 %, 2 % et 5 % du capital par trade, en euros sur le dépôt Kraken de 500 € (les plafonds de
perte de 5 €, 10 € et 25 € par trade décidés le 30 nov. 2026 valent 1 %, 2 % et 5 %) :
capital final, rendement annuel, pire baisse, plus longue période sous un sommet, 2 000 historiques alternatifs
(autant d'épisodes entiers que dans le passé, tirés au sort ; le nombre de trades varie et il est affiché) avec cas
défavorable, probabilité d'une baisse de 20 % et de 50 %, taille de position et levier nécessaire, critère de Kelly
(approximation m/E[R²] et maximum exact de E[log(1 + f·R)]) et sa borne basse. Aucun levier n'est recommandé.

## Mode papier
Deux registres de plans, rejoués heure par heure par `papier.py` (résultat net de frais et de glissement) :

| Fichier | Contenu |
|---|---|
| `papier/plans.csv` | Plans des analyses de Claude (format en tête de `papier.py`) |
| `papier/plans_regles.csv` | Plans des règles mécaniques S4 (short si biais ≤ −5), L7 (long si biais ≥ +5) et, depuis le 28 nov. 2026, CL (configuration C-L du backtest telle quelle : long sur cassure en clôture du plus haut des 20 jours), inscrits d'office par le robot : l'étalon que le jugement de Claude doit battre |
| `papier/annulations.csv` | Annulations (`id,annule_utc,motif`), jamais rétroactives |
| `papier/registre.csv` | Heure de première apparition et empreinte de chaque ligne (tenu par le robot ; fusionné ligne à ligne si deux passages se croisent, la vue la plus ancienne fait foi) |
| `papier/alertes.csv` | Alertes déjà envoyées |
| `papier/scenarios.csv` | Prévisions à 7 jours de chaque analyse (trois probabilités, deux seuils de prix), confrontées au prix à l'échéance : justesse des probabilités dans `rapport/papier.md` |
| `papier/configurations.csv` | Facultatif : code de configuration du backtest d'un plan (`id,configuration`), pour le tableau par configuration |

Les plans créés depuis le 15 nov. 2026 à 19 h UTC sont rejoués sur les bougies d'une heure du **contrat perpétuel Kraken** (`data/h1_kraken.csv`) ; les plans antérieurs restent sur le prix au comptant de Coinbase.

Règles d'intégrité :
- une ligne enregistrée ne change plus ; une modification est signalée (rapport et alerte) et le plan sort du critère ;
- un plan de Claude ne compte au critère que s'il a été enregistré avant son entrée ;
- pour remplacer un plan : une annulation, puis un nouveau plan.
- depuis le 20 nov. 2026 à 13 h UTC, au déclenchement d'un short de Claude, le robot refait le test « condition éliminatoire du short » du relevé (prix posé sur un support majeur, financement Kraken négatif, Fear & Greed ≤ 20) ; active ou indéterminée : plan abandonné (alerte). Les règles S4 et L7 n'y sont pas soumises.

Largeur des stops (`rapport/papier.md`, depuis le 28 nov. 2026) : pour chaque plan entré ou en attente, le stop
initial est rapporté à l'ATR des bougies de 4 heures (14 bougies closes avant l'entrée), avec la meilleure avance (MFE)
et le pire recul (MAE) en R. Un stop sous 1 ATR est signalé (⚠ dans le rapport, ligne dans l'alerte de déclenchement).
Diagnostic seulement : il ne change ni les résultats ni le critère.

Depuis le 28 nov. 2026 : chaque plan porte, dans `papier/resultats.csv`, le régime de marché à sa création (calculé
par le robot sur les seules bougies closes) ; les plans peuvent indiquer leur `strategie` et leur `version`
(colonnes facultatives, dans l'en-tête de `papier/plans.csv` depuis le 29 nov. 2026, vides sur les lignes
antérieures, ce qui ne change pas leur empreinte ; une ligne ne doit jamais avoir plus de champs que l'en-tête). Le
rapport papier sépare les plans de Claude créés avant et après la méthode 3.2 (stop d'au moins 1 ATR). Le rapport de
backtest classe chaque stratégie (abandonnée, dégradée, exploratoire, prometteuse, en papier, significative au
backtest, validée hors échantillon) avec des seuils écrits dans `backtest.py`. « Validée hors échantillon » ne
s'obtient que par le critère papier ci-dessous ; un avantage au backtest, même au test global, reste « dans
l'échantillon » (corrigé le 30 nov. 2026).

Critère de passage en réel (`rapport/papier.md`) : bilans à 30, 60 et 100 plans comptés clos, puis tous les 50 ;
un bilan est favorable si l'intervalle à 95 % (tirage par épisodes) est entièrement au-dessus de 0 R, avec au moins
10 épisodes de marché. Pas de conclusion entre deux bilans.

## Alertes
`alertes.py` ouvre une issue GitHub quand un plan de Claude se déclenche (ordres à vérifier, taille pour la perte au stop
prévue par le plan), la commente et la ferme à la sortie, et signale toute modification du registre. Depuis le 3 déc. 2026,
les plans des règles S4, L7 et CL ont aussi leur issue, signalés comme étalon. Notification sur le téléphone avec l'appli
GitHub (notifications activées pour ce dépôt). N'envoie rien hors de GitHub Actions. Un événement détecté plus de 48 h
après coup est enregistré sans alerte.

`.github/workflows/metronome.yml` lance « Collecte BTC » toutes les heures (GitHub ne tenait qu'un à trois de ses
lancements programmés par jour, avec des trous de plus de 20 heures) et se relance seul ; ses propres lancements
programmés, toutes les 4 heures, ne servent qu'à le redémarrer. Jeton du dépôt, aucun jeton personnel.

## Lecture mécanique dans le relevé
`regles.py` calcule, pour `data/dernier.md` : le biais mécanique du jour (cinq familles du backtest), l'état des
supports majeurs (moyennes 200 semaines et 200 jours, plus bas des 90 jours précédents), la règle du long de
retournement et la condition éliminatoire du short (support, financement en direct, peur extrême).

## Reproductibilité et contrôles (depuis le 29 nov. 2026)
- **Manifeste** : chaque rapport porte un identifiant de reproduction ; `rapport/manifeste_backtest.json` et
  `rapport/manifeste_papier.json` donnent le commit du code, les versions de Python et des bibliothèques, les
  paramètres (hypothèses d'exécution, seuils, nombre de tirages, graine 0), l'empreinte de chaque fichier de données
  lu et celle du résultat. Pour reproduire : prendre le commit du robot qui contient le rapport (données et rapport y
  sont enregistrés ensemble), installer `requirements-verrou.txt`, relancer le script, comparer les empreintes.
- **Hypothèses d'exécution** : `simulation.HYPOTHESES`, modifiables par variables d'environnement (`BTC_FRAIS`,
  `BTC_GLISSEMENT`, `BTC_GLISSEMENT_MARCHE`, `BTC_FRAIS_STRESS`, `BTC_GLISSEMENT_STRESS`). Le glissement des ordres
  au marché sans stop vaut 0 par défaut : hypothèse optimiste déclarée, le spread n'étant pas collecté.
- **Traçabilité des données** : `data/revisions.csv` consigne toute valeur passée modifiée par une source ;
  `data/premiere_vue.csv`, l'heure de première collecte de chaque ligne (reconstituée depuis Git du 14 au 29 nov.) ;
  la colonne `source` des prix dit qui les a fournis, et la source de secours ne fait que combler les trous.
- **Contrôles du rapport de backtest** (`verifications.py`) : fuite d'information (historique coupé à 3 dates, tout
  recalculé), profondeur d'historique (historique commencé 1, 2 et 4 ans plus tard), parité backtest / papier
  (chaque trade de S4, L7 et C-L rejoué par le moteur papier). Inspirés de Freqtrade, portés sur ce moteur.
- **Disponibilité au moment du signal** : la section « Qualité des données » du relevé compare l'heure de première
  collecte à l'heure de décision supposée par le backtest.
- **Validation du test global** : `audit/validation_spa.py` (seconde implémentation du Reality Check et du SPA,
  taux de rejet sur données synthétiques ; résultats dans `AUDIT.md`), en partie rejouée par les tests du dépôt.
- **Archives** : avant un changement du moteur, les rapports et manifestes publiés sont copiés dans
  `rapport/archives/` et ne sont plus modifiés.
- Audit et choix (Freqtrade, NautilusTrader), audit du moteur du 30 nov. 2026 : `AUDIT.md`. Décisions, périodes de conception et expérience
  prospective préinscrite : `JOURNAL.md`.

## Lancer à la main
Onglet **Actions**, « Collecte BTC », bouton **Run workflow**. Sur un ordinateur :
```
pip install -r requirements-verrou.txt   # versions exactes du robot
python tests/test_local.py   # tests sans réseau
python collecte.py && python papier.py && python alertes.py && python backtest.py
```
