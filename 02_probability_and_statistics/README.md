# 2. Probability and statistics

How to describe data, reason about chance and decide how much a sample can tell you.

## Key ideas

- **Mean and median**: the mean is pulled by extreme values, the median is not.
- **Bayes' theorem**: updates a belief when new evidence arrives. Rare events stay unlikely even after a positive test.
- **Central limit theorem**: averages of many values are close to normal, even when the values are not.
- **Confidence interval**: a range built by a method that contains the true value in, say, 95% of repeated samples.
- **p-value**: the chance of a result at least this extreme if there were no real effect.
- **Effect size**: how large a difference is. A tiny effect can still have a small p-value in a large sample.

## When to use what

| Situation | Use |
|---|---|
| One mean against a known value | One-sample t test |
| Two separate groups | Welch t test |
| The same people, before and after | Paired t test |
| Three or more groups | ANOVA, then Tukey |
| Two categories | Chi-square test |
| Counts per hour or day | Poisson distribution |

## Common mistakes

- Reading a p-value as the chance that there is no effect
- Reporting significance without the size of the effect
- Running many tests and showing only the significant ones
- Assuming that data is normal because the sample is large

## Labs

| Lab | You will build |
|---|---|
| [01_descriptive_statistics](01_descriptive_statistics.ipynb) | A comparison of two delivery teams |
| [02_probability_and_distributions](02_probability_and_distributions.ipynb) | Screening test, staffing and quality questions |
| [03_clt_and_confidence_intervals](03_clt_and_confidence_intervals.ipynb) | Sampling simulations and a bootstrap |
| [04_hypothesis_testing](04_hypothesis_testing.ipynb) | A full test report for a website change |

## Class labs

Longer practice notebooks from classroom teaching, updated for current Python libraries. Labs first taught in R have been rewritten in Python.

| Lab | Topic |
|---|---|
| [01_descriptive_statistics_and_z_scores](class_labs/01_descriptive_statistics_and_z_scores.ipynb) | Descriptive statistics and z-scores |
| [02_clt_confidence_intervals_and_tests](class_labs/02_clt_confidence_intervals_and_tests.ipynb) | Central limit theorem, confidence intervals and tests |
