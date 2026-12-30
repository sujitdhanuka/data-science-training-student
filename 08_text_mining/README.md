# 8. Text mining

Turn text into numbers that keep as much meaning as the task needs.

## Key ideas

- **Tokens and lemmas**: split text into units and reduce words to a dictionary form.
- **TF-IDF**: gives weight to words that are frequent here and rare elsewhere.
- **SVD**: finds a few topics behind many words (latent semantic analysis).
- **Word2vec**: learns one vector per word from its neighbours.
- **Sentence embeddings**: give one vector per sentence, so that you can search by meaning.

## When to use what

| Situation | Use |
|---|---|
| A fast, clear baseline | TF-IDF with logistic regression |
| Exact words, codes and names | TF-IDF or keyword search |
| Different words, same meaning | Embeddings |
| Names, places and dates | spaCy entities |

## Common mistakes

- Removing "not" as a stopword
- Fitting the vectoriser on the test text
- Assuming that opposite words get distant vectors
- Trusting automatic masking to remove every personal detail

## Labs

| Lab | You will build |
|---|---|
| [01_text_preprocessing_spacy](01_text_preprocessing_spacy.ipynb) | A cleaning and masking function |
| [02_tfidf_and_svd](02_tfidf_and_svd.ipynb) | A small search engine |
| [03_word2vec_and_embeddings](03_word2vec_and_embeddings.ipynb) | Skip-gram from scratch and search by meaning |
| [04_text_classification_and_sentiment](04_text_classification_and_sentiment.ipynb) | Topic and sentiment classifiers |
| [05_rule_based_nlp](05_rule_based_nlp.ipynb) | Rules for plurals, sentiment and patterns, and where they fail |
| [06_ngrams_and_markov_chains](06_ngrams_and_markov_chains.ipynb) | A text generator that counts word pairs |
| [07_sequence_labelling_hmm_crf](07_sequence_labelling_hmm_crf.ipynb) | A name finder with HMM and CRF models |

Lab 1 needs `python -m spacy download en_core_web_sm`. Lab 3 downloads a 90 MB model and lab 4 a 14 MB data set, once each.

## Class labs

Longer practice notebooks from classroom teaching, updated for current Python libraries. Labs first taught in R have been rewritten in Python.

| Lab | Topic |
|---|---|
| [01_text_preprocessing_nltk](class_labs/01_text_preprocessing_nltk.ipynb) | Text preprocessing with NLTK |
| [02_text_preprocessing_from_scratch](class_labs/02_text_preprocessing_from_scratch.ipynb) | Text preprocessing step by step |
| [03_tfidf_explained](class_labs/03_tfidf_explained.ipynb) | TF-IDF by hand |
| [04_svd_topics](class_labs/04_svd_topics.ipynb) | Find similar posts with SVD |
| [05_text_classification](class_labs/05_text_classification.ipynb) | Spam filter |
| [06_sentiment_analysis](class_labs/06_sentiment_analysis.ipynb) | Film review sentiment |
| [07_pagerank](class_labs/07_pagerank.ipynb) | PageRank |
