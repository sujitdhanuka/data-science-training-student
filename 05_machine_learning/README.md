# 5. Machine learning

Methods that learn patterns from data, and the habits that keep results honest.

## Key ideas

- **Supervised learning**: learns from known answers. **Unsupervised** learning looks for structure without them.
- **Bias and variance**: a model can be too simple, or too sensitive to its training data. Validation shows which.
- **Clustering**: groups similar rows. The groups are useful only if someone can describe and use them.
- **Association rules**: find items bought together. Lift shows whether the link is more than chance.
- **Collaborative filtering**: recommends items by using the choices of similar people or similar items.
- **Bagging**: averages many varied trees to reduce variance. **Boosting** adds small trees that correct earlier errors.
- **SVM**: finds the widest gap between classes. Kernels allow curved boundaries.

## When to use what

| Situation | Use |
|---|---|
| Rules that people must read | Small decision tree |
| A strong result with little tuning | Random forest |
| The best result on tables | Gradient boosting |
| Small data with a clear gap | SVM |
| Round groups, known number | K-means |
| Odd shapes and noise | DBSCAN |
| Unusual rows, no labels | Isolation forest or LOF |

## Common mistakes

- Judging a model on the data that trained it
- Using k-means without scaling
- Calling a rule useful because its confidence is high, without checking lift
- Trusting built-in feature importance when inputs are related
- Treating every outlier as an error

## Labs

| Lab | You will build |
|---|---|
| [01_supervised_unsupervised_bias_variance](01_supervised_unsupervised_bias_variance.ipynb) | Bias and variance measured by simulation |
| [02_clustering](02_clustering.ipynb) | Customer groups with names and actions |
| [03_association_rules](03_association_rules.ipynb) | Apriori from scratch |
| [04_recommendation_engine](04_recommendation_engine.ipynb) | Three recommenders against a baseline |
| [05_decision_tree_and_random_forest](05_decision_tree_and_random_forest.ipynb) | A split finder, bagging and forests |
| [06_boosting](06_boosting.ipynb) | Boosting from scratch and XGBoost |
| [07_svm_and_knn](07_svm_and_knn.ipynb) | Margins, kernels and nearest neighbours |
| [08_outlier_analysis](08_outlier_analysis.ipynb) | A ranked review list for payments |

## Class labs

Longer practice notebooks from classroom teaching, updated for current Python libraries. Labs first taught in R have been rewritten in Python.

| Lab | Topic |
|---|---|
| [01_clustering_cereals](class_labs/01_clustering_cereals.ipynb) | Group breakfast cereals |
| [02_clustering_retail](class_labs/02_clustering_retail.ipynb) | Group retail customers |
| [03_knn](class_labs/03_knn.ipynb) | Nearest neighbours |
| [04_decision_trees](class_labs/04_decision_trees.ipynb) | Decision trees |
| [05_svm_back_orders](class_labs/05_svm_back_orders.ipynb) | Support vector machines for back orders |
| [06_random_forest_xgboost](class_labs/06_random_forest_xgboost.ipynb) | Random forest and boosting on tennis points |
