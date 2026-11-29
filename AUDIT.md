# Audit de reproductibilité et de robustesse (29 nov. 2026)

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
