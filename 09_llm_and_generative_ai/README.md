# 9. LLMs and generative AI

How language models work inside, and how to build reliable tools with them.

## Key ideas

- **Token**: the unit a model reads. Cost and limits are counted in tokens.
- **Attention**: lets each token take information from earlier ones.
- **Temperature**: controls how adventurous the choice of the next token is.
- **Vector database**: finds passages by meaning and filters them by metadata.
- **RAG**: gives the model the right passages before it answers.
- **Agent**: a loop in which the model picks a tool, your code checks and runs it, and the result goes back.
- **GAN**: two networks that compete, one drawing and one spotting fakes.
- **LoRA**: trains a small correction and leaves the original weights alone.

## When to use what

| Situation | Use |
|---|---|
| Better wording or format | A better prompt |
| Private or changing facts | RAG |
| Fixed steps | A chain |
| Steps not known in advance | An agent with limits |
| A fixed style at scale | Fine-tuning |

## Common mistakes

- Changing prompts without measuring
- Blaming the model when the right passage was never retrieved
- Running model output without checking it
- Using fine-tuning to add facts
- Writing API keys in a notebook

## Labs

| Lab | You will build |
|---|---|
| [01_tokenisation](01_tokenisation.ipynb) | A byte-pair encoder |
| [02_attention_and_mini_gpt](02_attention_and_mini_gpt.ipynb) | A small GPT trained on plays |
| [03_running_llms](03_running_llms.ipynb) | Sampling, memory and quantisation |
| [04_prompt_engineering](04_prompt_engineering.ipynb) | A measured prompt with checked output |
| [05_embeddings_and_vector_database](05_embeddings_and_vector_database.ipynb) | An index by hand, FAISS and Chroma |
| [06_rag](06_rag.ipynb) | A question-answering system with tests |
| [07_chains_and_memory](07_chains_and_memory.ipynb) | Chains, routing and chat memory |
| [08_agentic_ai](08_agentic_ai.ipynb) | A tool-using agent with limits and approval |
| [09_finetuning_lora](09_finetuning_lora.ipynb) | LoRA from scratch and with PEFT |
| [10_from_rnn_to_attention](10_from_rnn_to_attention.ipynb) | A sequence model, before and after attention |
| [11_training_tokenisers](11_training_tokenisers.ipynb) | Your own tokenisers, compared |
| [12_example_selection_and_output_parsers](12_example_selection_and_output_parsers.ipynb) | Prompts that pick their own examples, and replies turned into checked data |
| [13_loading_and_splitting_documents](13_loading_and_splitting_documents.ipynb) | Loaders for text, CSV, JSON, web pages and PDFs, and a recursive splitter |
| [14_summarising_long_documents](14_summarising_long_documents.ipynb) | Stuff, map-reduce and refine, compared on facts kept |
| [15_questions_to_sql](15_questions_to_sql.ipynb) | A guarded assistant that queries a database |
| [16_vector_search_in_sqlite](16_vector_search_in_sqlite.ipynb) | Search by meaning inside SQLite |
| [17_quiz_maker](17_quiz_maker.ipynb) | A project: multiple-choice questions with quality checks |
| [18_generative_adversarial_networks](18_generative_adversarial_networks.ipynb) | A GAN and a Wasserstein GAN that draw digits |

A good order is 1–3, 10–11 (how models work), 4, 12 (prompts), 5, 16, 13, 6 (search and RAG), 7, 14, 15, 8 (chains and agents), 9, then the project in 17. Lab 18 stands alone.

## Open-source notebooks

The [open_source](open_source/README.md) folder has notebooks by **Sebastian Raschka**, **Andrej Karpathy** and **Valentina Alto**, with their licences. They are not part of the course code.

## Before you start

- The labs use small open models on an ordinary processor, with **no API key**. The first run downloads about 1.5 GB.
- `local_llm.py` loads the shared chat model. Set `LAB_MODEL` to try another one.
- Small models make mistakes. The labs use them to teach testing and safe design, so read the wrong answers closely.
- Allow 2 to 5 minutes for the slower cells in labs 2, 6, 9, 14, 15, 17 and 18.
