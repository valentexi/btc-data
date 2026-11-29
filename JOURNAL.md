# Journal des hypothèses

Chaque décision qui touche une règle, un paramètre ou une convention, avec les données qui l'ont guidée. Règle :
**une période qui a servi à concevoir ou modifier une règle ne compte plus comme test indépendant de cette règle.**
Toute modification d'une règle crée une nouvelle version ; le décompte papier de la nouvelle version repart de zéro.
Ce fichier est versionné : la date de chaque entrée est vérifiable dans l'historique Git.

## Décisions

| Date | Décision | Données regardées avant de décider | Conséquence pour l'interprétation |
|---|---|---|---|
| 15 nov. 2026 | Règles S4 (short si biais ≤ −5) et L7 (long si biais ≥ +5), plan du backtest (stop 4 %, objectif 6,5 %, 7 jours), suivies en papier | Backtest complet 2017-2026 | Le backtest de S4 et L7 est **dans l'échantillon** : seuls les trades papier à partir du 16 nov. 2026 les confirment |
| 20 nov. 2026 | Condition éliminatoire du short (support, financement, peur) au déclenchement des shorts de Claude | Relevés de novembre 2026 | Ne s'applique qu'aux déclenchements postérieurs ; S4 et L7 n'y sont pas soumises |
| 28 nov. 2026 | Biais v2 : on-chain et macro pris à la veille (`RETARD_JOURS`) | Délais de publication mesurés sur l'historique Git (16-28 nov.) ; décision méthodologique, prise avant de regarder l'effet sur les résultats | Le backtest de S4 a baissé (+0,24 → +0,07 R par trade) ; en papier, S4 et L7 notées « v2 » |
| 28 nov. 2026 | Diagnostic de largeur des stops (ATR) dans le rapport papier | 3 plans clos de Claude | Diagnostic seulement, aucun plan ni résultat modifié |
| 28 nov. 2026 | Grille de sensibilité du stop (0,5 à 3 ATR), régimes (moyenne 200 jours × ATR face à sa médiane de 180 jours), test global (Reality Check, SPA) | Définitions fixées sans optimisation, mais **après** avoir vu le backtest | Les régimes et la grille sont des diagnostics ; le test global les compte comme des essais supplémentaires |
| 28 nov. 2026 | **C-L v1 suivie en papier** (configuration C-L du backtest telle quelle, paramètres figés) | Tout l'historique 2017-2026, dont la grille de sensibilité (C-L seule à avoir un plateau) et le test global (p ≈ 0,8) | **Choisie après inspection de tout l'historique : son backtest ne confirme rien.** Seuls les trades papier à partir du 29 nov. 2026 la mettent à l'épreuve |
| 29 nov. 2026 | Plans C-L en papier : objectifs en R sur l'entrée réelle et bornes de distance au stop, comme `backtest.trades_h4` (aucun plan C-L n'était encore inscrit) | Contrôle de parité backtest / papier | Convention alignée avant le premier trade ; pas de nouvelle version |
| 29 nov. 2026 | Méthode 3.2 : stop minimal d'1 ATR(14) de 4 h pour les plans de Claude créés à partir du 29 nov. ; configurations « abandonnées » du classement plus proposées | Grille de sensibilité du stop (0,5 ATR moins bon que 1,25-1,5 ATR dans toutes les configurations, coûts dégradés) et diagnostic papier (P015, P018 stoppés à 0,77 et 0,83 ATR) | Les plans de Claude ultérieurs suivent une règle de stop différente : au premier bilan, comparer avant et après le 29 nov. |
| 30 nov. 2026 | Risque réel : la perte au stop découle du stop placé à l'invalidation de la thèse et de la taille ; plafond par trade selon la solidité de la lecture (faible 5 €, moyenne 10 €, forte 25 €) ; capital 500 € ; limites de perte jour −2 %, semaine −4 %, pause −10 %, papier seul −20 % ; levier choisi à chaque trade (x2 à x5 en général, jamais x1), liquidation au moins deux fois plus loin que le stop ; un seul take profit en réel | Décision de Valentin (« 2,50 € par trade, sans levier » était un malentendu) | Aucun effet sur le papier, qui se lit en R : les deux objectifs et le critère restent inchangés. La simulation du risque (`risque.py`) porte désormais sur 500 € et 0,5 à 5 % par trade |
| 29 nov. 2026 | Backtest : un trade encore ouvert à la fin des données bloque désormais toute entrée après lui (`trades_jour`, `trades_h4`) ; contrôle de fuite : un signal de 4 h sur la dernière bougie de l'historique coupé n'est plus comparé | Les tests du dépôt échouaient depuis la collecte de 19 h 56 : la coupure tombait sur une cassure (signal C-S émis seulement si la bougie d'entrée suivante existe), puis un trade L4/L5 inachevé, non compté, libérait la position pour un second trade | Effet de bord, pas une donnée future lue. Vrai backtest : aucun trade changé (3 954 trades), aucune fuite. Corrige « une position à la fois » à la fin de l'historique |
| 29 nov. 2026 | En-tête de `papier/plans.csv` complété (`strategie`, `version`) ; plans de Claude séparés avant et après la méthode 3.2 dans `rapport/papier.md` ; compteur du critère inchangé (pas de remise à zéro) | Une ligne à 20 champs faisait échouer la lecture d'un fichier à 18 colonnes (essai local) ; registre vérifié : 0 anomalie, empreintes inchangées | Aucun résultat passé ne change. Au premier bilan, lire la ligne « méthode 3.2 et suivantes » à côté du total |
| 29 nov. 2026 | Étalon D-S mécanique en papier : **non retenu** | Rythme du backtest : 45 trades D-S en près de 10 ans, soit ≈ 5 par an | Au premier bilan des plans de Claude (quelques mois), il n'aurait que 2 ou 3 trades : comparaison sans valeur. Repère gardé : « short systématique à chaque plan de Claude » du rapport papier |
| 29 nov. 2026 | Veille quotidienne : une prévision à 7 jours par jour (source « veille »), jugée à part des analyses à la demande dans `rapport/papier.md` | 6 prévisions résolues en 15 jours, toutes issues d'analyses à la demande | Série à cadence fixe ; les prévisions quotidiennes se recouvrent : seules les prévisions indépendantes comptent comme observations |

## Expérience prospective en cours (préinscrite le 29 nov. 2026)

- **Règles** : S4 v2, L7 v2, CL v1, inscrites d'office par le robot (`papier/plans_regles.csv`), paramètres figés dans
  `regles.py` et `backtest.py`. Plans de Claude : configuration notée dans `papier/configurations.csv` ou la note.
- **Données de confirmation** : uniquement les trades entrés **après** le 29 nov. 2026 à 0 h UTC pour CL, après le
  16 nov. 2026 pour S4 et L7 (v1 jusqu'au 28 nov., v2 ensuite ; la version est notée dans `resultats.csv`).
- **Exécution évaluée** : perpétuel Kraken PF_XBTUSD en bougies d'une heure, frais et glissement de `simulation.py`.
- **Critère, fixé avant tout résultat** : bilan à 30 trades clos par règle (puis 60, 100, tous les 50). Favorable si
  l'intervalle à 95 % par tirage d'épisodes est entièrement au-dessus de 0 R, avec au moins 10 épisodes. Défavorable
  (« dégradée ») si l'intervalle est entièrement sous 0 R. Sinon : pas de conclusion. Aucune conclusion entre deux
  bilans.
- **Interdit** : changer un paramètre d'une règle en cours d'expérience. Un changement = nouvelle version, décompte à
  zéro, entrée dans ce journal.
- **Rythme attendu** (backtest) : C-L ≈ 14 trades par an, L7 ≈ 11, S4 ≈ 5. Atteindre 30 trades clos prendra donc
  de l'ordre de deux ans pour C-L : c'est le prix d'une confirmation honnête.
