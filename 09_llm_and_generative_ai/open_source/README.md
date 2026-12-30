# Open-source notebooks by other authors

These notebooks were **not written for this course**. They are the work of the authors below, who published them on GitHub under open licences. They are here so that you can read them next to the course labs. Each folder has the author's licence file.

| Folder | Author | Original | Licence |
|---|---|---|---|
| [raschka_llms_from_scratch](raschka_llms_from_scratch) | **Sebastian Raschka**, code for *Build a Large Language Model (From Scratch)*, Manning | [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) | Apache 2.0 |
| [karpathy_zero_to_hero](karpathy_zero_to_hero) | **Andrej Karpathy**, *Neural Networks: Zero to Hero* | [karpathy/nn-zero-to-hero](https://github.com/karpathy/nn-zero-to-hero) | MIT |
| [alto_building_llm_applications](alto_building_llm_applications) | **Valentina Alto**, code for *Building LLM Powered Applications*, Packt | [PacktPublishing/Building-LLM-Powered-Applications](https://github.com/PacktPublishing/Building-LLM-Powered-Applications) | MIT |

## What was changed

- **Raschka:** no changes to the files. Only the main code of each chapter is here. These are earlier versions of the files; the original repository is updated often.
- **Karpathy:** no changes, except that saved outputs were removed from `micrograd_lecture_first_half_roughly.ipynb`.
- **Alto:** saved outputs were removed from every notebook. The film data files are not included; get them from the original repository.

Please use the original repositories for the newest versions, and to report problems with this code.

## Before you run them

- They need other packages, and sometimes other versions, than the course labs. Use a separate environment and follow the original instructions.
- Raschka's chapters 5 to 7 download model weights. They are slow without a GPU.
- Karpathy's `makemore` notebooks need `names.txt` from [karpathy/makemore](https://github.com/karpathy/makemore).
- Alto's notebooks need paid API keys. Keep keys in a `.env` file. Never put a key in a notebook. Some of the LangChain functions they use have since been moved or removed.

## Where they fit

| Course lab | Read next to it |
|---|---|
| 10 From RNN to attention | Raschka chapter 3 |
| 11 Training tokenisers | Raschka chapter 2 |
| The LLM from scratch labs | Raschka chapters 4 and 5, Karpathy `makemore` |
| Fine-tuning labs | Raschka chapters 6 and 7, Alto chapter 11 |
| Prompt, RAG and agent labs | Alto chapters 4 to 10 |
