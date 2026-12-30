# 3. Statistical methods

Models that are quick to fit and easy to explain. They are strong baselines for the later modules.

## Key ideas

- **Linear regression**: predicts a number with a weighted sum. Least squares chooses the weights.
- **Residual analysis**: checks the assumptions by looking at the errors: no curve, no funnel, no single point in control.
- **Logistic regression**: predicts a probability. Its weights act on the odds.
- **Naive Bayes**: treats inputs as independent within each class. It is simple, fast and often good for text.
- **Regularisation**: shrinks weights to reduce overfitting. Lasso can set them to zero.
- **PCA**: replaces many related columns with a few new ones that keep most of the variation.

## When to use what

| Situation | Use |
|---|---|
| Predict a number and explain why | Linear regression |
| Predict yes or no with a probability | Logistic regression |
| Many related inputs, few rows | Ridge or elastic net |
| Find the few inputs that matter | Lasso |
| Picture many columns in two dimensions | PCA |
| A quick baseline for text | Naive Bayes |

## Common mistakes

- Reading a coefficient as a cause
- Ignoring related inputs: a high R² with no significant variable is the sign
- Using accuracy when the classes are unbalanced
- Forgetting to scale before PCA or regularisation
- Choosing a threshold on the test set

## Labs

| Lab | You will build |
|---|---|
| [01_simple_linear_regression](01_simple_linear_regression.ipynb) | Stopping distance model with intervals |
| [02_multiple_regression_and_residuals](02_multiple_regression_and_residuals.ipynb) | Fuel economy model, variable selection and diagnostics |
| [03_logistic_regression](03_logistic_regression.ipynb) | Tumour classifier with a cost-based threshold |
| [04_naive_bayes](04_naive_bayes.ipynb) | A classifier written from scratch |
| [05_regularisation](05_regularisation.ipynb) | Ridge, lasso and elastic net compared |
| [06_pca](06_pca.ipynb) | PCA from scratch and in a pipeline |
