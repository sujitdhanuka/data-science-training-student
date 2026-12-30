# 4. Time series

Data in time order needs its own methods, because each value depends on earlier ones.

## Key ideas

- **Trend, season and remainder**: the three parts of many series. The season may be added or multiplied.
- **Stationary**: the mean, spread and pattern of dependence stay the same over time.
- **AR**: uses past values. **MA** uses past shocks. The **I** in ARIMA is the number of differences.
- **SARIMA**: repeats the same idea at the seasonal lag. SARIMAX adds outside variables.
- **Spurious regression**: two unrelated trending series can look strongly related.
- **Granger causality**: the past of one series helps to forecast another. This is prediction, not proof of cause.

## When to use what

| Situation | Use |
|---|---|
| Any forecast, first of all | Seasonal naive baseline |
| Clear trend and season | Holt-Winters |
| Short-term dependence, no season | ARIMA |
| Season as well | SARIMA |
| Known future events or prices | SARIMAX |
| Several series that affect each other | VAR |

## Common mistakes

- Splitting the data at random and not by time
- Comparing AIC between models with different differencing
- Mixing up the starting assumptions of the ADF and KPSS tests
- Regressing one trending series on another
- Reporting a forecast without its interval

## Labs

| Lab | You will build |
|---|---|
| [01_decomposition_and_smoothing](01_decomposition_and_smoothing.ipynb) | Smoothing methods against a baseline |
| [02_stationarity_ar_ma](02_stationarity_ar_ma.ipynb) | Naming AR and MA models from their plots |
| [03_arima](03_arima.ipynb) | A full ARIMA workflow with a rolling test |
| [04_sarima_and_sarimax](04_sarima_and_sarimax.ipynb) | Seasonal forecasts and promotion effects |
| [05_spurious_regression_and_granger](05_spurious_regression_and_granger.ipynb) | False relationships and tests for useful ones |

## Class labs

Longer practice notebooks from classroom teaching, updated for current Python libraries. Labs first taught in R have been rewritten in Python.

| Lab | Topic |
|---|---|
| [01_forecasting_methods_compared](class_labs/01_forecasting_methods_compared.ipynb) | Nine ways to forecast a price |
| [02_arima_step_by_step](class_labs/02_arima_step_by_step.ipynb) | Build a seasonal ARIMA model step by step |
| [03_tractor_sales](class_labs/03_tractor_sales.ipynb) | Tractor sales |
| [04_arima_with_outside_data](class_labs/04_arima_with_outside_data.ipynb) | ARIMA with outside data (ARIMAX) |
| [05_granger_causality](class_labs/05_granger_causality.ipynb) | Granger causality, and a check on the data first |
| [06_spurious_regression](class_labs/06_spurious_regression.ipynb) | Milk and jobs, a spurious regression |
