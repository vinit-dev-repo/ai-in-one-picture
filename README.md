# AI in One Picture

**From Python to AI agents: eight visual, runnable cheat sheets.**

Each sheet teaches one area of AI as a story. Someone asks for something, and every request needs exactly one new idea. The idea is explained in plain words, worked by hand with small numbers, written as a formula, planned in everyday language, and only then coded. Diagrams, named mistakes and self-check questions run all the way through.

8 notebooks · 104 runnable code cells · 56 diagrams · 62 named mistakes · 40 self-check questions

## Start here: the learning order

Work through them in order. Each one assumes the ones before it.

| # | Sheet | You learn | Story world | Open | Guide |
|---|---|---|---|---|---|
| 01 | [Python](01-python-essentials.ipynb) | Enough Python to read and write every other sheet | Pustak Corner, a lending library | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/01-python-essentials.ipynb) | [guide](guides/01-python-essentials.md) |
| 02 | [Maths for Data Science](02-maths-for-data-science.ipynb) | The linear algebra, calculus, probability and statistics behind ML | Ras Bar, a juice stall | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/02-maths-for-data-science.ipynb) | [guide](guides/02-maths-for-data-science.md) |
| 03 | [Machine Learning](03-machine-learning.ipynb) | Classical machine learning, end to end | QuickBite, a food-delivery app | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/03-machine-learning.ipynb) | [guide](guides/03-machine-learning.md) |
| 04 | [Deep Learning](04-deep-learning.ipynb) | Neural networks, from one neuron to a trained digit reader | A postal sorting office | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/04-deep-learning.ipynb) | [guide](guides/04-deep-learning.md) |
| 05 | [Computer Vision](05-computer-vision.ipynb) | How computers see: convolutions to vision transformers | LeafLens, a plant-nursery app | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/05-computer-vision.ipynb) | [guide](guides/05-computer-vision.md) |
| 06 | [Natural Language Processing](06-natural-language-processing.ipynb) | Text, from counting words to attention and transformers | Chai Junction, an online tea shop | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/06-natural-language-processing.ipynb) | [guide](guides/06-natural-language-processing.md) |
| 07 | [Generative AI](07-generative-ai-llms-rag-agents.ipynb) | LLMs, prompting, RAG, tools, agents, MCP, fine-tuning, evaluation | GharTech's support assistant | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/07-generative-ai-llms-rag-agents.ipynb) | [guide](guides/07-generative-ai-llms-rag-agents.md) |
| 08 | [Artificial Intelligence](08-ai-big-picture.ipynb) | Search, games, planning, rules, and responsible AI | Dabba, a campus delivery robot | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/08-ai-big-picture.ipynb) | [guide](guides/08-ai-big-picture.md) |

```
01 Python  ->  02 Maths  ->  03 Machine Learning  ->  04 Deep Learning  ->  05 Computer Vision
                                              04 Deep Learning  ->  06 NLP  ->  07 Generative AI
08 AI big picture: read any time after 01; it ties the others together
```

### Shorter routes

| If you want | Read |
|---|---|
| to build with LLMs, RAG and agents quickly | 01, then 07, then 06 for what is under the hood |
| classical machine learning for tabular data | 01, 02, 03 |
| deep learning for images | 01, 02, 03 (sections 1 to 7), 04, 05 |
| a map of the whole field before going deep | 08 first |

## How every sheet teaches

The method is the same in all eight, so once you know it for one you know it for all. The full version is in [TEACHING-STYLE.md](TEACHING-STYLE.md).

1. **A request in a story.** A named person asks for something concrete. The next idea appears only when the story needs it.
2. **In plain words.** The idea with no jargon.
3. **By hand.** Numbers small enough to do on paper.
4. **The formula.** The same arithmetic in symbols, every symbol named.
5. **Why this, and the alternatives.** What else could be used, and when.
6. **The plan, in plain words.** Numbered steps before every code cell.
7. **Code.** The long way, then the library shortcut, with a check that they agree.
8. **A diagram** that answers one stated question.
9. **A named mistake** and its cure.
10. **Check yourself.** A question with the answer folded away.

## Running the notebooks

**In Colab.** Click a badge in the table above. The notebooks use only libraries Colab already has, and the diagrams are embedded, so there is nothing to install or upload.

**On your machine.**

```bash
git clone https://github.com/vinit-dev-repo/ai-in-one-picture.git
cd ai-in-one-picture
pip install -r requirements.txt
jupyter lab
```

Run each notebook from the top. Every notebook is saved with its outputs, so you can also just read it.

**What runs and what is shown for reading.** Sheets 01 to 03 and 08 run in full. Sheets 04 to 06 build everything in NumPy and scikit-learn; the PyTorch, Keras and Hugging Face equivalents are shown as code to read and are not executed. Sheet 07 needs no API key: it uses small labelled stand-ins for the language model and the embedding model, and real code for everything around them.

## What is in the repository

| Path | Contents |
|---|---|
| `01-...ipynb` to `08-...ipynb` | the eight sheets, with outputs |
| `guides/` | one guide per sheet: what it covers, how it teaches, its sections, diagrams and named mistakes |
| `assets/` | every diagram as a standalone SVG, grouped by sheet |
| `TEACHING-STYLE.md` | the method used to write the sheets, as a reusable specification |
| `build/` | the sources the notebooks are generated from, and the scripts that build them |
| `requirements.txt` | what to install to run them locally |

## Guides to each sheet

- [01. Python in One Picture](guides/01-python-essentials.md): Enough Python to read and write every other sheet: values, containers, loops, functions, classes, files, and a first look at NumPy and pandas.
- [02. Maths for Data Science in One Picture](guides/02-maths-for-data-science.md): The linear algebra, calculus, probability and statistics that machine learning is written in, each tied to a question a stall owner would ask.
- [03. Machine Learning in One Picture](guides/03-machine-learning.md): Classical machine learning end to end: preparing data, regression, classification, evaluation, diagnosis, trees and ensembles, clustering, PCA, anomaly detection, recommenders, reinforcement learning, and shipping a model.
- [04. Deep Learning in One Picture](guides/04-deep-learning.md): Neural networks from one neuron to a trained digit reader: layers, activations, forward and backward propagation, optimisers, initialisation, regularisation, tuning, and the family of architectures.
- [05. Computer Vision in One Picture](guides/05-computer-vision.md): How computers see: images as arrays, convolution, padding and pooling, CNNs, augmentation and transfer learning, the landmark architectures, detection, segmentation, embeddings, and vision transformers.
- [06. Natural Language Processing in One Picture](guides/06-natural-language-processing.md): Text from counting to attention: tokens, bag of words, TF-IDF, Naive Bayes, embeddings, edit distance, n-gram language models, RNNs, sequence-to-sequence, attention, the transformer, subword tokens and pretrained models.
- [07. Generative AI in One Picture](guides/07-generative-ai-llms-rag-agents.md): Large language models and how to build with them: next-token prediction, sampling, cost, prompting, hallucination and grounding, embeddings and vector search, RAG, hybrid search and reranking, retrieval metrics, tool use, agents, MCP, skills, context engineering, fine-tuning and LoRA, evaluation and safety.
- [08. Artificial Intelligence in One Picture](guides/08-ai-big-picture.md): The parts of AI that are not machine learning, and the questions around all of it: search and A*, minimax, constraint satisfaction, rules and knowledge, Q-learning, genetic algorithms, and responsible AI.

## Conventions used throughout

- A data table has one **row per example** and one **column per feature**. The exceptions are stated where they occur.
- Random numbers are seeded, so you see the same output on every run.
- Hand calculations are repeated in code and checked with `assert`.
- Plots and diagrams share one dark colour scheme; a colour means the same thing across a sheet.

## About

Written and maintained by Vinit Kumar Sharma. The choice of topics follows widely used introductory courses in machine learning, deep learning and NLP so that nothing standard is missing; the stories, explanations, examples, code and diagrams here are original.

Found a mistake or an unclear step? Open an issue with the sheet number and section.
