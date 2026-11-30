# Audit de reproductibilité et de robustesse (29 nov. 2026) et audit du moteur (30 nov. 2026)

## 1. Diagnostic avant modification

### Faits observés dans le code
- `simulation.simuler` : frais de 0,05 % à l'entrée et à la sortie, glissement de 0,10 % sur les seules sorties par stop ;
  stop prioritaire quand stop et objectif sont touchés dans la même bougie ; ouverture au-delà du stop = sortie à
  l'ouverture ; financement réel réparti sur les bougies du jour, résultat « avec financement » NaN s'il manque.
- `papier.evaluer` rejoue les plans avec la même fonction `simuler`, sur le perpétuel Kraken en bougies d'une heure.
- Graines fixes (`graine=0`) dans `stats.ic_episodes`, `stats.tests_multiples`, `risque.simulations`, mais non
  enregistrées dans les rapports. Aucun rapport ne notait le code, les versions des bibliothèques ou les données lues.
- `requirements.txt` ne fixe que des minimums ; la CI installait la dernière version à chaque passage.
- Test « aucun regard vers l'avenir » (`tests/test_local.py`) : configurations 4 h et une règle journalière seulement.

### Défauts confirmés
| Défaut | Preuve | Gravité |
|---|---|---|
| La source de secours (Kraken) réécrivait jusqu'à 720 jours de lignes Coinbase, sans trace de provenance | `collecte.src_prix`, `src_h4` + `outils.fusionner` (`combine_first` donne la priorité aux nouvelles valeurs) ; 70 révisions de lignes dans `btc_jour.csv` sur l'historique Git, dont un haut alternant entre 68 380 et 68 376,61 | Moyenne : prix d'exécution d'un autre marché, mélangés en silence |
| Révisions silencieuses des valeurs passées | 15 révisions du financement Deribit, 6 de l'on-chain dans l'historique Git ; aucune trace dans le dépôt | Moyenne : un rapport passé n'est pas reproductible à l'identique |
| Heure de collecte non conservée | Les délais de publication de l'étape 1 ont dû être reconstitués depuis Git | Faible à moyenne |
| Convention C-L différente entre backtest et papier | Papier : objectifs fixés sur la clôture ; backtest : sur l'ouverture réelle (`trades_h4`) | Moyenne ; aucun plan C-L encore inscrit |
| Moyenne 200 semaines définie différemment | `backtest.charger` : 1 400 clôtures journalières ; `regles.supports_majeurs` : 200 clôtures hebdomadaires | Faible ; **non corrigé** (changer `regles.py` modifierait la condition éliminatoire du short décidée le 20 nov.) |

### Hypothèses optimistes, désormais déclarées
- Aucun glissement à l'entrée au marché (ouverture) ni à la sortie en fin de durée (clôture) : `GLISSEMENT_MARCHE = 0`.
- Ordre limite exécuté dès que le prix touche le niveau (équivaut à `prob_fill_on_limit = 1` dans NautilusTrader).

### Invérifiable avec les données disponibles
- Spread réel, profondeur du carnet, exécution des ordres limites : aucune donnée de carnet collectée.
- Heure exacte de publication des sources : l'heure de collecte n'en est qu'une borne haute (passages toutes les 3 à 9 h).
- Ordre réel du haut et du bas dans une bougie.

## 2. Freqtrade et NautilusTrader

| Pratique | Problème résolu ici | Décision |
|---|---|---|
| Freqtrade, lookahead-analysis (backtest complet comparé à des backtests coupés) | Une fuite dans un indicateur ou un signal non couvert par le test existant | **Portée** dans `verifications.py` : historique coupé à 3 dates, 37 séries comparées (indicateurs, biais, régime, ATR, signaux des 31 règles) et trades clos. Résultat : 0 écart sur environ 380 000 valeurs |
| Freqtrade, recursive-analysis (dépendance à la profondeur d'historique) | Un indicateur qui dépendrait de tout le passé donnerait d'autres signaux en direct | **Portée** : historique commençant 1, 2 et 4 ans plus tard ; toutes les séries se stabilisent après leur fenêtre (maximum : moyenne 200 semaines, 1 399 jours) |
| Freqtrade, comparaison backtest / exécution simulée continue | Le papier et le backtest pourraient ne pas suivre les mêmes conventions | **Portée** : chaque trade du backtest de S4, L7 et C-L est rejoué par `papier.evaluer` ; 255 trades sur 255 identiques (après alignement de C-L) |
| Freqtrade, export des trades et paramètres | Analyse indépendante | Déjà `rapport/trades.csv` ; paramètres désormais dans `rapport/manifeste_backtest.json` |
| Freqtrade, reproduction d'une règle dans le moteur Freqtrade | Vérification par un moteur indépendant | **Non retenu** : il faudrait traduire les règles en stratégie Freqtrade (entrée à l'ouverture suivante, sorties partielles à 1,2 R, stop ramené à l'entrée, stop prioritaire dans la bougie, financement journalier réparti, données Coinbase et on-chain hors Freqtrade). Freqtrade ne gère pas nativement plusieurs de ces conventions ; l'équivalence ne serait vérifiable qu'au prix d'un portage plus gros que le moteur lui-même. La parité backtest / papier couvre déjà une vérification par un second chemin de code |
| NautilusTrader, moteur événementiel, catalogue Parquet | Exécution plus réaliste | **Non retenu** : avec des bougies seules, NautilusTrader simule aussi un chemin fictif dans la bougie (ouverture, haut, bas, clôture) et ne peut pas recréer un carnet qui n'a pas été collecté. La limite démontrée ici (ordre du haut et du bas inconnu) est déjà traitée par la convention prudente du stop prioritaire |
| NautilusTrader, modèles de remplissage explicites (`prob_fill_on_limit`, `prob_slippage`, graine) | Hypothèses d'exécution implicites | **Repris comme pratique** : hypothèses explicites et modifiables (`simulation.HYPOTHESES`, variables `BTC_FRAIS`, `BTC_GLISSEMENT`, `BTC_GLISSEMENT_MARCHE`...), enregistrées dans le manifeste |

## 3. Changements réalisés

| Changement | Fichiers | Raison |
|---|---|---|
| Hypothèses d'exécution explicites et modifiables, glissement des ordres au marché déclaré (0 par défaut) | `simulation.py` | Transparence ; valeurs par défaut inchangées, résultats identiques |
| Chargement d'une fenêtre d'historique | `backtest.charger(depuis, jusqu_a)` | Contrôles de fuite et de profondeur |
| Contrôles de fuite, de profondeur et de parité backtest / papier sur données réelles, dans `rapport/backtest.md` | `verifications.py`, `backtest.py` | Fuite d'information, dépendance à l'historique, cohérence des conventions |
| Objectifs C-L en R sur l'entrée réelle, bornes de distance au stop, en papier | `papier.py`, `regles.py`, `collecte.py` | Convention identique au backtest |
| Provenance des prix et secours qui comble sans écraser | `outils.fusionner`, `outils.ecrire_h4`, `collecte.py` | Fin du mélange silencieux de fournisseurs |
| Journal des révisions et heure de première collecte | `outils.py`, `data/revisions.csv`, `data/premiere_vue.csv` (reconstitué depuis Git pour le 14-29 nov.) | Reproductibilité, mesure des délais de publication |
| Disponibilité au moment du signal, mesurée | `qualite.py` (section du relevé) | Vérifier `RETARD_JOURS` en continu |
| Manifeste de reproduction (code, versions, paramètres, graine, empreintes des données et du résultat) | `manifeste.py`, `backtest.py`, `papier.py` | Rapports reproductibles et comparables |
| Versions des bibliothèques figées en CI | `requirements-verrou.txt`, `.github/workflows/collecte.yml` | Même rapport pour les mêmes données |
| Journal des hypothèses et expérience prospective préinscrite | `JOURNAL.md` | Séparer conception et confirmation |

## 4. Limites restantes
- Exécution : spread, profondeur et ordres limites non modélisés faute de données ; glissement des ordres au marché
  supposé nul (déclaré, modifiable).
- Bougies : backtest sur Coinbase au comptant en 4 h, papier sur le perpétuel Kraken en 1 h ; écart de prix mesuré
  faible (médiane 0,01 %), mais la résolution plus fine du papier peut trancher autrement un stop et un objectif
  touchés dans la même bougie de 4 h.
- Données : révisions et heure de collecte suivies seulement depuis le 29 nov. 2026 (avant : reconstitution Git du
  14 au 29 nov., heures de commit, bornes hautes) ; provenance des lignes de prix antérieures non enregistrée.
- Contrôles de fuite : ils ne vérifient que ce qui passe par `charger`, `regles_jour` et `configurations_h4` ; un
  signal jamais déclenché n'est pas mis à l'épreuve. Un contrôle propre n'établit aucune rentabilité.
- Moyenne 200 semaines : définitions différentes entre backtest et relevé (voir plus haut).
- Contrôle de fuite, 29 nov. 2026 au soir : deux faux écarts dus à la coupure (signal de 4 h émis seulement si la bougie d'entrée suivante existe ; trade inachevé qui libérait la position). Le second était un vrai défaut, corrigé : après un trade encore ouvert à la fin des données, plus aucune entrée. Aucun trade du vrai backtest n'a changé.

## 5. Audit du moteur (30 nov. 2026)

Objet : `simulation.py`, `stats.py`, `risque.py`, `backtest.py`. But : fiabiliser le moteur, pas améliorer les résultats.
Aucune règle ni aucun seuil de trading changé, aucune stratégie supprimée, aucune donnée historique réécrite. Rapports
et manifestes d'avant : `rapport/archives/2026-11-30_avant_audit_407b26c/`. Chaque modification est dans `JOURNAL.md`.

### Diagnostic et décision

| Point | Fonction | Constat | Type | Décision |
|---|---|---|---|---|
| Ordre limite et stop dans la bougie d'exécution | `simulation.simuler` | Le scénario signalé (stop déclenché par un mouvement antérieur à l'entrée) est impossible : un ordre limite n'est rempli au niveau qu'en venant de l'ouverture, et le prix franchit forcément le niveau avant un stop situé au-delà. Vrai défaut : un ordre rempli **à l'ouverture** ignorait les objectifs de sa bougie (trop pessimiste) | bug | Objectifs ignorés seulement pour un remplissage en cours de bougie |
| Financement | `simulation.barres`, `simuler`, `backtest.charger`, `papier` | Total du jour réparti également ; bougie de sortie comptée entière ; jours de 20 à 23 taux horaires sommés (18 jours Deribit, 6 Kraken). Erreur mesurée : 0,0006 R par trade en médiane, 0,058 R au plus | bug (jours incomplets) et convention (présence) | Jour incomplet inconnu ; présence partielle : payé s'il coûte, jamais reçu ; papier aux taux horaires Kraken. Taux horaires Deribit non conservés (option retenue à la validation) |
| Bootstrap des simulations de risque | `risque.simulations` | `tir[:len(r)]` coupait le dernier épisode (effet mesuré : 0,4 point au plus sur la probabilité de baisse) | convention | Autant d'épisodes entiers que dans le passé ; nombre de trades variable, affiché |
| Reality Check, SPA, bootstrap stationnaire | `stats.tests_multiples` | Conforme à White (2000) et Hansen (2005) : statistiques, recentrage consistant au seuil −√(2 log log n), studentisation, p-valeurs | aucun défaut | Validation ajoutée (ci-dessous), aucune correction |
| Kelly | `risque.kelly` | m/E[R²] est le maximum de l'approximation d'ordre 2 de E[log(1 + f·R)], non sa solution exacte | convention | Kelly exact affiché à côté |
| Pire baisse | `risque.pire_baisse` | Correct | — | — |
| Plus longue baisse | `risque.plus_longue_baisse_jours` | Comptait le temps passé au sommet ; partait de la première sortie | bug | Corrigé ; aucune durée changée pour les quatre stratégies suivies |
| Walk-forward | `backtest.walk_forward`, `classer` | Présenté comme « hors échantillon » ; ne corrige ni le choix des paramètres, ni la conception des familles, ni la procédure de sélection, ni les tests multiples. Statut « validée hors échantillon » accordé sur le seul backtest (règle du 28 nov.) | bug de présentation | Pseudo hors échantillon avec tableau des biais ; « validée » par le seul critère papier |

### Validation du test global (`audit/validation_spa.py`)
Seconde implémentation écrite d'après les articles : variance de long terme par le noyau du bootstrap stationnaire
(stats.py : écart-type des moyennes bootstrap), tirages générés autrement. Sur les mêmes données, avec des tirages
indépendants, les p-valeurs concordent à l'erreur de tirage près (écart de 0,032 au plus sur 21 jeux). Elle donne aussi les
variantes « basse » et « haute » de Hansen, dans l'ordre attendu (basse ≤ consistante ≤ haute).

Taux de rejet au seuil de 5 % : 2 500 jours, 30 règles, une sortie de trade 3 % des jours, 399 tirages par test.

| Cas | Jeux | Reality Check | SPA |
|---|---|---|---|
| Aucune rentable | 1 500 | 4,9 % | 5,7 % |
| Variances très différentes (×0,3 à ×4), toutes nulles | 1 500 | 6,3 % | 5,7 % |
| 30 nulles fortement corrélées (ρ = 0,9) | 1 500 | 4,4 % | 4,4 % |
| Toutes perdantes (−0,2 R) | 1 500 | 0,0 % | 0,1 % |
| Une seule rentable (+0,5 R) parmi 29 nulles | 400 | 69,2 % | 68,8 % |
| Une rentable parmi 29 nettement perdantes (−0,5 R) | 400 | 65,8 % | 91,0 % |
| Une rentable peu volatile parmi 29 nulles très volatiles | 400 | 4,5 % | 68,8 % |

Erreur de Monte-Carlo : ±0,6 point avec 1 500 jeux, ±1,1 avec 400. Lecture :
- **Taille** : proche de 5 % quand aucune règle n'est rentable. Le SPA est à 5,7 %, soit 1,2 erreur-type au-dessus :
  au plus une légère tendance à trop conclure, sans effet sur le verdict actuel (p = 0,97). Le Reality Check passe à
  6,3 % quand les variances diffèrent.
- **Dépendance** : des règles très corrélées ne sont pas trop pénalisées (4,4 %). Le tirage commun à toutes les
  règles garde leurs corrélations.
- **Puissance** : le SPA fait nettement mieux que le Reality Check quand des règles perdantes ou très volatiles
  entourent la bonne, comme l'annonce Hansen. Le SPA ne dépend pas de l'échelle de chaque règle : c'est vérifié dans
  les tests du dépôt.
- **Limites** : R gaussiens, sans grappes de volatilité ni queues épaisses. Pas de comparaison au paquet `arch` de
  K. Sheppard, qui n'est pas installé.

### Avant / après, stratégie par stratégie
Mêmes données (commit `407b26c`), même heure de référence, rapports archivés. R et coûts dégradés : identiques pour les
3 953 trades appariés. Un trade L6 entre le 2019-05-05 au lieu du 2019-05-04, avec le même R : le 1er mai 2019 n'a que
23 taux horaires, sa moyenne de financement sur 3 jours n'existe plus le 4. Résultat avec financement : 1 343 trades
changés (35 par les jours incomplets, 0,012 R au plus ; 1 318 par la présence partielle, 0,058 R au plus, jamais plus
favorables), 2 devenus inconnus. Test global (SPA p = 0,97 avec filtres de régime), verdicts, classement, contrôles de
fuite et parité (255 trades sur 255) : inchangés.

| Règle | Trades | R moyen avant → après | R coûts dégradés avant → après | Trades avec financement avant → après | R avec financement : avant → après bugs → après conventions |
|---|---|---|---|---|---|
| L0 | 516 → 516 | +0,009 → +0,009 | -0,040 → -0,040 | 394 → 394 | -0,045 → -0,045 → -0,045 |
| L1 | 230 → 230 | -0,133 → -0,133 | -0,186 → -0,186 | 179 → 179 | -0,151 → -0,151 → -0,152 |
| L2 | 211 → 211 | -0,102 → -0,102 | -0,155 → -0,155 | 161 → 161 | -0,119 → -0,119 → -0,120 |
| L3 | 19 → 19 | -0,469 → -0,469 | -0,530 → -0,530 | 18 → 18 | -0,438 → -0,438 → -0,439 |
| L4 | 231 → 231 | -0,174 → -0,174 | -0,229 → -0,229 | 135 → 135 | -0,160 → -0,160 → -0,162 |
| L5 | 131 → 131 | -0,220 → -0,220 | -0,276 → -0,276 | 86 → 86 | -0,215 → -0,215 → -0,217 |
| L6 | 273 → 273 | +0,027 → +0,027 | -0,021 → -0,021 | 273 → 273 | +0,031 → +0,031 → +0,030 |
| L7 | 80 → 80 | +0,196 → +0,196 | +0,154 → +0,154 | 76 → 76 | +0,147 → +0,147 → +0,147 |
| S0 | 517 → 517 | -0,049 → -0,049 | -0,098 → -0,098 | 395 → 394 | -0,035 → -0,035 → -0,036 |
| S1 | 75 → 75 | -0,132 → -0,132 | -0,186 → -0,186 | 49 → 49 | -0,286 → -0,286 → -0,287 |
| S2 | 87 → 87 | -0,137 → -0,137 | -0,191 → -0,191 | 87 → 86 | -0,101 → -0,102 → -0,108 |
| S3 | 217 → 217 | -0,048 → -0,048 | -0,096 → -0,096 | 161 → 161 | -0,064 → -0,064 → -0,064 |
| S4 | 44 → 44 | +0,072 → +0,072 | +0,027 → +0,027 | 38 → 38 | +0,062 → +0,062 → +0,062 |
| A-L | 116 → 116 | -0,150 → -0,150 | -0,237 → -0,237 | 94 → 94 | -0,172 → -0,172 → -0,172 |
| A-L+ | 49 → 49 | -0,110 → -0,110 | -0,199 → -0,199 | 48 → 48 | -0,103 → -0,103 → -0,103 |
| A-S | 208 → 208 | -0,079 → -0,079 | -0,177 → -0,177 | 173 → 173 | -0,037 → -0,037 → -0,040 |
| A-S+ | 59 → 59 | -0,174 → -0,174 | -0,276 → -0,276 | 46 → 46 | -0,172 → -0,172 → -0,172 |
| B-L-mm200 | 28 → 28 | -0,239 → -0,239 | -0,333 → -0,333 | 26 → 26 | -0,291 → -0,291 → -0,291 |
| B-L-mm200s | 29 → 29 | +0,168 → +0,168 | +0,076 → +0,076 | 29 → 29 | +0,161 → +0,161 → +0,160 |
| B-L-mm50 | 109 → 109 | +0,009 → +0,009 | -0,084 → -0,084 | 83 → 83 | +0,092 → +0,092 → +0,092 |
| B-S-mm200 | 35 → 35 | -0,269 → -0,269 | -0,378 → -0,378 | 35 → 35 | -0,262 → -0,262 → -0,263 |
| B-S-mm200s | 24 → 24 | -0,483 → -0,483 | -0,597 → -0,597 | 24 → 24 | -0,475 → -0,475 → -0,476 |
| B-S-mm50 | 107 → 107 | -0,039 → -0,039 | -0,138 → -0,138 | 83 → 83 | -0,054 → -0,054 → -0,056 |
| C-L | 131 → 131 | +0,095 → +0,095 | +0,021 → +0,021 | 101 → 101 | +0,003 → +0,003 → +0,003 |
| C-L+ | 83 → 83 | +0,038 → +0,038 | -0,038 → -0,038 | 75 → 75 | +0,002 → +0,002 → +0,002 |
| C-S | 67 → 67 | -0,107 → -0,107 | -0,183 → -0,183 | 52 → 52 | -0,121 → -0,121 → -0,121 |
| C-S+ | 44 → 44 | +0,009 → +0,009 | -0,061 → -0,061 | 31 → 31 | +0,141 → +0,140 → +0,140 |
| D-L | 97 → 97 | -0,207 → -0,207 | -0,301 → -0,301 | 79 → 79 | -0,316 → -0,316 → -0,316 |
| D-L+ | 63 → 63 | -0,243 → -0,243 | -0,332 → -0,332 | 56 → 56 | -0,292 → -0,292 → -0,292 |
| D-S | 45 → 45 | -0,114 → -0,114 | -0,212 → -0,212 | 34 → 34 | -0,104 → -0,105 → -0,105 |
| D-S+ | 29 → 29 | -0,044 → -0,044 | -0,134 → -0,134 | 20 → 20 | +0,044 → +0,044 → +0,043 |

Risque (S4, L7, C-L, D-S) :
- capital historique, pire baisse et durée de baisse : inchangés ;
- simulations : probabilité d'une baisse de 20 % déplacée de 2,6 points au plus (S4 à 2 % : 14,3 → 11,7 %), ruine à
  5 % de 1,3 point au plus (S4 : 6,2 → 4,9 %) ;
- trades par historique simulé : S4 29 à 63, L7 63 à 99, C-L 115 à 148, D-S 42 à 48 ;
- Kelly exact : S4 6,0 %, L7 17,6 %, C-L 7,6 %, D-S 0 %, et 0 % pour les quatre sur la borne basse.

Papier : R identique pour les 20 plans. R avec financement de 6 plans clos décalé de 0,005 R au plus (taux horaires et
présence partielle).

### Pourquoi les chiffres bougent si peu
Aucune correction ne touche le R du backtest :
- le backtest n'a pas d'ordre limite ;
- le financement n'entre que dans le résultat « avec financement » et dans le signal de L6 ;
- les autres changements portent sur la simulation du risque et sur la présentation.

Le verdict reste donc celui d'avant : **aucune stratégie n'a démontré d'avantage exploitable.**

### Limites restantes
- Financement : taux horaires Deribit (avant novembre 2025) non conservés, total journalier réparti également. Mode de
  paiement exact non confirmé par la documentation consultée (Kraken : l'horodatage est le début de la période ; pages
  d'aide Kraken et Deribit inaccessibles), d'où la convention prudente sur les bougies tenues en partie.
- Suivi de tendance avec financement : les jours au financement inconnu sont sautés (variation reportée sur le jour
  suivant, sans financement).
- Ordre limite dont l'ouverture est déjà au-delà du stop : plan annulé, pas une petite perte immédiate. Sur un marché
  ouvert en continu, ce cas suppose un plan créé avec le prix déjà au-delà de son stop.
- Kelly : calculé avec une espérance supposée connue, ce qui surestime le bon niveau de risque.
