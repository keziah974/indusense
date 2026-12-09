# Synthèse — optimisation des hyperparamètres (InduSense, prédiction de panne à 24 h)

Notebook : `optimisation_hyperparametres.ipynb`. Données : Gold de la formatrice, cible corrigée (sans l'heure en cours), split temporel fourni.
Modèles : les deux modèles alternatifs du B5, forêt aléatoire et XGBoost.

## Méthode

**Optuna** (échantillonneur TPE, graine 42), **40 essais par modèle**. Le premier essai reprend les réglages du B5, pour mesurer le point de départ
avec la même procédure.

- **Validation croisée temporelle sur le train uniquement** : `TimeSeriesSplit` en 5 plis, avec un écart de 24 h entre entraînement et évaluation.
  La cible regarde 24 h en avant ; sans cet écart, l'entraînement verrait le début de la période évaluée.
- **Métrique optimisée** : la PR-AUC moyenne sur les 5 plis. Elle convient aux classes déséquilibrées (17 % de pannes) et c'est la même qu'au B5.
- **Élagage** : un essai sous la médiane des précédents après un pli est arrêté. 30 essais sur 80 ont été arrêtés, et la recherche complète a pris
  environ 12 minutes.
- **Espace de recherche** :
  - forêt : nombre d'arbres, taille minimale des feuilles, part des variables et part des lignes par arbre ;
  - XGBoost : nombre d'arbres, pas d'apprentissage, profondeur, poids minimal des feuilles, part des lignes et des variables, régularisation L2.
  - La compensation du déséquilibre reste fixée.
- **Évaluation** : chaque version (B5, puis optimisée) est réentraînée sur tout le train. Le seuil d'alerte est fixé sur la validation (rappel ≥ 80 %).
  La version est mesurée une seule fois sur le test, et un bootstrap par jour indique si l'écart est significatif.
- **MLflow** : chaque essai est enregistré (hyperparamètres, PR-AUC par pli, statut), ainsi que les modèles finaux avec leurs métriques.

## Pourquoi Optuna

| | Grid Search | Randomized Search | **Optuna** |
|---|---|---|---|
| Principe | toutes les combinaisons | combinaisons tirées au hasard | essais guidés par les précédents |
| Point fort | exhaustif, simple | budget fixe, couvre bien les grands espaces | trouve vite les bonnes zones, élague, mesure l'importance des réglages |
| Limite | explose avec 7 réglages | n'apprend pas de ses essais | dépendance en plus, risque de sur-ajuster la validation croisée |

Ici, un essai coûte environ 15 s pour la forêt, et XGBoost a 7 réglages. Avec un budget de quelques dizaines d'essais, il faut que chaque essai
compte : c'est la force d'Optuna. La consigne demande aussi les réglages les plus influents, qu'Optuna calcule directement.

## Résultats

| | Forêt aléatoire | XGBoost |
|---|---|---|
| PR-AUC validation croisée, B5 → optimisé | 0,540 → 0,550 | 0,527 → 0,549 |
| PR-AUC test, B5 → optimisé | 0,596 → 0,591 (non significatif) | 0,588 → 0,588 (non significatif) |
| Écart train − test, B5 → optimisé | 0,387 → 0,264 | 0,174 → 0,148 |
| Réglages les plus influents | part des lignes par arbre (0,62), part des variables (0,26) | part des variables (0,29), pas d'apprentissage (0,27), poids minimal des feuilles (0,15) |

- **Le gain en validation croisée ne se retrouve pas sur le test.** Il est plus petit que la variation d'un pli à l'autre (PR-AUC de 0,40 à 0,64
  selon la période), et le meilleur de 40 essais est toujours un peu optimiste.
- **Les réglages ne sont pas le facteur limitant.** Des configurations très différentes plafonnent toutes autour de 0,55–0,60. Pour progresser,
  il faut de meilleures variables.
- **Le sur-apprentissage est réduit.** La forêt du B5 mémorisait le train (PR-AUC 0,98 sur le train contre 0,60 sur le test). La version optimisée
  injecte plus de hasard : chaque arbre ne voit que 20 % des lignes. L'écart baisse d'un tiers, à performance égale. Les scores en validation
  croisée, en validation et sur le test restent proches : la recherche n'a pas sur-ajusté.
- **Le nombre d'arbres compte peu** (environ 5 % de l'importance).
- **Forêt et XGBoost restent à égalité** après optimisation (écart de 0,003 sur le test, non significatif).

**Conclusion** : on garde la forêt aléatoire, avec les réglages optimisés. Elle offre la même performance qu'au B5, mémorise moins et devrait
donc être plus robuste. L'optimisation n'a pas amélioré le score : elle a montré où se trouve la vraie marge de progrès, c'est-à-dire les variables.
