# 10. Explainable AI and governance

Explain a model, check who it may harm, and record enough for others to judge it.

## Key ideas

- **Shapley value**: the fair share of a prediction that belongs to one input.
- **SHAP**: calculates Shapley values quickly. **LIME** fits a simple model around one case.
- **Global and local**: what drives the model overall, and what drove one decision.
- **Proxy**: a column that stands in for a sensitive one, such as distance for group.
- **Model card**: a short record of purpose, data, results by group and limits.
- **Drift**: new data that no longer looks like the training data.

## When to use what

| Situation | Use |
|---|---|
| Why did this person get this result? | Local SHAP values or a counterfactual |
| What drives the model? | Global SHAP summary |
| Is anyone treated differently? | Metrics for each group |
| Can we release it? | Model card and checklist |
| Is it still valid? | Drift checks and review dates |

## Common mistakes

- Reading an explanation of the model as a cause in the world
- Believing that dropping a sensitive column removes bias
- Reporting only overall accuracy
- Treating one fairness measure as the whole answer

## Labs

| Lab | You will build |
|---|---|
| [01_shap_and_lime](01_shap_and_lime.ipynb) | Exact Shapley values and LIME by hand |
| [02_fairness_and_model_cards](02_fairness_and_model_cards.ipynb) | A group report, a model card and a release gate |
