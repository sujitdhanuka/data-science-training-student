# Data science training: student labs

One hundred and four hands-on notebooks, from first steps in Python to language models, explainable AI and automated checks. Each lab gives you a problem, some starter code and empty cells to fill in.

| # | Module | Labs | Class labs | Topics |
|---|---|---|---|---|
| 1 | [Python for data science](01_python_for_data_science/README.md) | 5 | 7 | Python, NumPy, pandas, data cleaning |
| 2 | [Probability and statistics](02_probability_and_statistics/README.md) | 4 | 2 | Distributions, central limit theorem, intervals, tests |
| 3 | [Statistical methods](03_statistical_methods/README.md) | 6 | 7 | Linear and logistic regression, residuals, Naive Bayes, regularisation, PCA |
| 4 | [Time series](04_time_series/README.md) | 5 | 6 | Smoothing, AR, MA, ARIMA, SARIMA, Granger causality |
| 5 | [Machine learning](05_machine_learning/README.md) | 8 | 6 | Bias and variance, clustering, association rules, recommendations, trees, ensembles, SVM, outliers |
| 6 | [Visualisation and storytelling](06_visualisation_and_storytelling/README.md) | 3 | 1 | Chart choice, exploration, a story for decision makers |
| 7 | [Neural networks](07_neural_networks/README.md) | 4 | 4 | Backpropagation, MLP, DNN, CNN, autoencoders |
| 8 | [Text mining](08_text_mining/README.md) | 7 | 7 | spaCy, TF-IDF, SVD, word2vec, embeddings, sentiment |
| 9 | [LLMs and generative AI](09_llm_and_generative_ai/README.md) | 18 | – | Tokens, a mini GPT, prompts, vector databases, RAG, agents, text-to-SQL, fine-tuning, GANs |
| 10 | [Explainable AI and governance](10_explainable_ai_and_governance/README.md) | 2 | – | SHAP, LIME, fairness, model cards |
| 11 | [Vibe coding and CI/CD](11_vibe_coding_and_cicd/README.md) | 2 | – | AI-assisted coding, Git, GitHub Actions |

## How to work

1. Read the module README for the main ideas.
2. Open a lab and run the cells in order.
3. Write your code below each `TODO`. Hints are in the comments.
4. Run the check cell under the exercise. It prints "passed" when your answer is right.
5. Try the stretch task at the end.

If a check fails, read the check itself. It shows exactly what is expected. Some exercises ask for a chart or a written answer and have no check.

## Class labs

Most modules have a `class_labs` folder with longer practice notebooks and real data. Start with the numbered labs, then use these for more practice. Some have no check cells, and a few take 3 to 5 minutes to run.

## Set up

Use Python 3.12.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

The tree drawings in the module 5 class labs also need the [Graphviz](https://graphviz.org/download/) program.

Modules 7 to 9 also need:

```bash
pip install -r requirements-ai.txt
python -m spacy download en_core_web_sm
```

No API key and no graphics card are needed. Module 9 downloads about 1.5 GB of open models on first use.

## Data and sources

- Most data in the numbered labs is synthetic and created inside the notebooks. All names and companies in it are invented.
- `cars`, `mtcars` and `AirPassengers` are classic teaching data sets published with R. Other sets come with scikit-learn and statsmodels.
- The class labs use public teaching data. Each lab names its source at the top where it is known. Names have been removed from the Titanic data. The data belongs to its original owners, so check their terms before you use it for anything else.
- The Shakespeare extract is in the public domain. 20 Newsgroups is downloaded by scikit-learn when needed.
- The open models are downloaded from Hugging Face under their own licences and are not stored here.

## Credits

The [open_source folder](09_llm_and_generative_ai/open_source/README.md) holds work by other authors, each under its own licence:

- **Sebastian Raschka**, *Build a Large Language Model (From Scratch)*: [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch), Apache 2.0
- **Andrej Karpathy**, *Neural Networks: Zero to Hero*: [karpathy/nn-zero-to-hero](https://github.com/karpathy/nn-zero-to-hero), MIT
- **Valentina Alto**, *Building LLM Powered Applications*: [PacktPublishing/Building-LLM-Powered-Applications](https://github.com/PacktPublishing/Building-LLM-Powered-Applications), MIT

Two Python class labs use examples from the *CS231n Python NumPy Tutorial* by **Justin Johnson** ([cs231n/cs231n.github.io](https://github.com/cs231n/cs231n.github.io), MIT).

## Further reading

- *An Introduction to Statistical Learning*, James, Witten, Hastie, Tibshirani and Taylor
- *Forecasting: Principles and Practice*, Hyndman and Athanasopoulos
- *Interpretable Machine Learning*, Christoph Molnar
- *Build a Large Language Model (From Scratch)*, Sebastian Raschka
- *Neural Networks: Zero to Hero*, video course by Andrej Karpathy
