"""Write the repository README from the notebook sources, so its counts and index never drift from the notebooks."""
import importlib, os, re, sys

OUT = sys.argv[1]
REPO = "vinit-dev-repo/ai-in-one-picture"
COLAB = f"https://colab.research.google.com/github/{REPO}/blob/main/"
BADGE = "https://colab.research.google.com/assets/colab-badge.svg"

SHEETS = [
    dict(n="01", slug="python-essentials", title="Python in One Picture", parts=["py_1.txt", "py_2.txt"], figs="py_figs", assets="01-python",
         world="Corner Library, a small lending library run by your aunt Elena. You move her paper ledger into Python.",
         asker="Elena", needs="Nothing. This is the starting point.",
         gives="Enough Python to read and write every other sheet: values, containers, loops, functions, classes, files, a first look at NumPy and pandas, and the smaller pieces met in other people's code (properties, closures, regular expressions, async).",
         hand="Tracing: you follow what the computer will do on paper (which label points where, what a loop adds up) before running it.",
         notes="Every code cell runs with the standard library plus NumPy and pandas. There are no formulas; 'by hand' means tracing execution."),
    dict(n="02", slug="maths-for-data-science", title="Maths for Data Science in One Picture", parts=["ma_1.txt", "ma_2.txt"], figs="ma_figs", assets="02-maths",
         world="Fresh Press, Marco's juice stall. You become his numbers person.",
         asker="Marco", needs="Sheet 01, and school arithmetic.",
         gives="The linear algebra and calculus that machine learning is written in, with a first pass over probability and statistics, each tied to a question a stall owner would ask. It runs from linear systems to SVD, and from derivatives to Hessians, Taylor series and Lagrange multipliers.",
         hand="Every formula is first an arithmetic sum with two fruits and small dollar amounts: prices from two bills, a 3-4-5 order vector, the best price on a profit curve, 10,000 bank notes through a pen test.",
         notes="Code checks each hand result with an assert, then repeats it with NumPy or SciPy."),
    dict(n="03", slug="statistics", title="Statistics in One Picture", parts=["st_1.txt", "st_2.txt", "st_3.txt"], figs="st_figs", assets="03-statistics",
         world="Sweet Spot, Amara's sweet shop, where 500-gram boxes are packed and every question is about whether a number can be trusted.",
         asker="Amara", needs="Sheets 01 and 02.",
         gives="Probability and statistics in full: describing data, the rules of probability, counting, Bayes, random variables, the named distributions, joint distributions and correlation, sampling distributions and the central limit theorem, estimation, confidence intervals, hypothesis tests, A/B tests and ANOVA, regression inference, chi-square tests, and information measures.",
         hand="Seven box weights summarised, a tray of 20 sweets, two cooks and an underweight box, a four-row complaint table, a carton of ten, a 2x2 joint table, six intervals, three tests, a paired comparison of six shops, a five-point regression, and two chi-square tables.",
         notes="Every hand result is repeated in code and checked with an assert. Simulations show what a confidence level, a false-alarm rate and peeking at an A/B test really mean."),
    dict(n="04", slug="machine-learning", title="Machine Learning in One Picture", parts=[f"ml_{i}.txt" for i in range(1, 6)], figs="ml_figs", assets="04-machine-learning",
         world="QuickBite, a food-delivery app. You are its first machine learning engineer and Maya is your manager.",
         asker="Maya", needs="Sheets 01 to 03.",
         gives="Classical machine learning end to end: preparing data, regression, classification, evaluation, diagnosis, trees and ensembles, clustering, PCA, anomaly detection, recommenders, reinforcement learning, shipping a model, and SMOTE, AdaBoost and matrix factorisation.",
         hand="Three orders on a line, one gradient-descent step, a 100-order confusion matrix, a ten-order entropy split, six customers clustered, a five-stop street for reinforcement learning.",
         notes="The longest sheet. One synthetic order book runs through every section. XGBoost is optional; the notebook runs without it."),
    dict(n="05", slug="deep-learning", title="Deep Learning in One Picture", parts=["dl_1.txt", "dl_2.txt"], figs="dl_figs", assets="05-deep-learning",
         world="A postal sorting office. Mr. Rossi wants a machine that reads handwritten postal-code digits.",
         asker="Rossi", needs="Sheets 01, 02 and 04.",
         gives="Neural networks from one neuron to a trained digit reader: layers, activations, forward and backward propagation, optimisers, initialisation, regularisation, tuning, the family of architectures, and warm-up schedules, 1D convolution, embeddings and VAEs.",
         hand="One neuron on two pixels, a three-neuron XOR network, a one-weight backpropagation, three momentum updates, a five-unit dropout mask.",
         notes="The network is written from scratch in NumPy, including backpropagation with a gradient check, so nothing is hidden. PyTorch and Keras versions are shown for reading and are not executed."),
    dict(n="06", slug="computer-vision", title="Computer Vision in One Picture", parts=["cv_1.txt", "cv_2.txt"], figs="cv_figs", assets="06-computer-vision",
         world="LeafLens, an app for Hana's plant nursery that has to recognise flowers, read price tags and find pots on a shelf.",
         asker="Hana", needs="Sheet 05.",
         gives="How computers see: images as arrays, convolution, padding and pooling, CNNs, augmentation and transfer learning, the landmark architectures, detection, segmentation, embeddings, vision transformers, and the classic toolkit of colour spaces, thresholds, morphology, edges and affine transforms.",
         hand="A 3x3 filter slid over a 4x4 image, the output-size formula on four cases, a weight count for a convolution layer, IoU of two boxes, a triplet loss, the patch count of a vision transformer.",
         notes="Runs on NumPy, SciPy and scikit-learn and a sample photo that ships with scikit-learn. CNN training code in PyTorch and Keras is shown for reading and is not executed."),
    dict(n="07", slug="natural-language-processing", title="Natural Language Processing in One Picture", parts=["nl_1.txt", "nl_2.txt"], figs="nl_figs", assets="07-nlp",
         world="Tea Junction, Lena's online tea shop, drowning in reviews and search queries.",
         asker="Lena", needs="Sheets 04 and 05.",
         gives="Text from counting to attention: tokens, bag of words, TF-IDF, Naive Bayes, embeddings, edit distance, n-gram language models, RNNs, sequence-to-sequence, attention, the transformer, subword tokens, pretrained models, and NER, POS tagging, parsing, ROUGE, negative sampling and LSH.",
         hand="A two-review bag of words, Laplace smoothing for one word, capital-city vector arithmetic, a three-sentence bigram model with its perplexity, a one-number RNN, attention as a two-shelf lookup, three byte-pair merges.",
         notes="Uses a made-up set of 20 reviews so every number can be checked by eye. Fine-tuning code with Hugging Face is shown for reading and is not executed."),
    dict(n="08", slug="generative-ai-llms-rag-agents", title="Generative AI in One Picture", parts=["ga_1.txt", "ga_2.txt"], figs="ga_figs", assets="08-generative-ai",
         world="HomeTech, a home-appliance company. Sofia runs support and wants an assistant called Milo.",
         asker="Sofia", needs="Sheet 07 helps; sheet 01 is enough to follow the code.",
         gives="Large language models and how to build with them: next-token prediction, sampling, cost, prompting, hallucination and grounding, embeddings and vector search, RAG, hybrid search and reranking, retrieval metrics, tool use, agents, MCP, skills, context engineering, fine-tuning and LoRA, evaluation and safety.",
         hand="Softmax over three next tokens at three temperatures, the cost of one support answer, cosine similarity of three vectors, reciprocal rank fusion of two rankings, a two-step agent trace, LoRA's parameter count.",
         notes="No API key is needed. A language model and an embedding model are replaced by small, clearly labelled stand-ins, while the chunking, retrieval, fusion, prompt building, tool loop, agent loop and evaluation code is the real logic. A real API call is shown for reading."),
    dict(n="09", slug="ai-big-picture", title="Artificial Intelligence in One Picture", parts=["ai_1.txt"], figs="ai_figs", assets="09-ai",
         world="A college campus with a lunch-box delivery robot called Pico, and Professor Chen who wants it clever.",
         asker="Professor", needs="Sheet 01. Reading it after 04 and 08 shows how the pieces connect.",
         gives="The parts of AI that are not machine learning, and the questions around all of it: search and A*, minimax, constraint satisfaction, rules and knowledge, Q-learning, genetic algorithms, responsible AI, and logic, value iteration, policy gradients, Monte Carlo tree search and adversarial examples.",
         hand="Two frontier nodes ranked by A*, a four-leaf minimax tree, a three-delivery schedule, three rules chained, one Q-learning update, a selection-rate ratio.",
         notes="Everything runs on NumPy. The robot's campus is a 7x10 grid used by three different sections."),
]

for s in SHEETS:
    text = "\n".join(open(p, encoding="utf-8").read() for p in s["parts"])
    s["file"] = f'{s["n"]}-{s["slug"]}.ipynb'
    s["sections"] = re.findall(r"^# (\d+)\. (.+)$", text, flags=re.M)
    s["mistakes"] = [m.rstrip(".") for m in re.findall(r"\*\*Named mistake: (.+?)\*\*", text)]
    s["plans"] = re.findall(r"^#%% plan (.+)$", text, flags=re.M)
    s["requests"] = re.findall(r"^\| (\d+) \| \"(.+?)\" \| (.+?) \|", text, flags=re.M)
    figs = importlib.import_module(s["figs"]).FIGURES
    order = re.findall(r"^#%% fig (\w+)$", text, flags=re.M)
    s["figures"] = [(f'{i:02d}-{name.replace("_", "-")}.svg', figs[name]()[1], figs[name]()[2]) for i, name in enumerate(order, 1)]
    s["code_cells"] = len(re.findall(r"^#%% code$", text, flags=re.M))
    s["checks"] = text.count("<details>")

SHORT = {'01': 'Enough Python to read and write every other sheet', '02': 'Linear algebra and calculus, with first probability', '03': 'Probability, distributions, confidence intervals, hypothesis tests', '04': 'Classical machine learning, end to end', '05': 'Neural networks, from one neuron to a trained digit reader', '06': 'How computers see: convolutions to vision transformers', '07': 'Text, from counting words to attention and transformers', '08': 'LLMs, prompting, RAG, tools, agents, MCP, fine-tuning, evaluation', '09': 'Search, games, planning, logic, and responsible AI'}
WORLD = {'01': 'Corner Library, a lending library', '02': 'Fresh Press, a juice stall', '03': 'Sweet Spot, a sweet shop', '04': 'QuickBite, a food-delivery app', '05': 'A postal sorting office', '06': 'LeafLens, a plant-nursery app', '07': 'Tea Junction, an online tea shop', '08': "HomeTech's support assistant", '09': 'Pico, a campus delivery robot'}

NEEDS = {'01': 'nothing', '02': '01', '03': '01, 02', '04': '01 to 03', '05': '01, 02, 04', '06': '05', '07': '04, 05', '08': '01 (07 helps)', '09': '01'}

total = lambda k: sum(len(s[k]) if isinstance(s[k], list) else s[k] for s in SHEETS)
R = ["# AI in One Picture", "",
     "**From Python to AI agents: nine visual, runnable cheat sheets.**", "",
     "Each sheet teaches one area of AI as a story. Someone asks for something, and every request needs exactly one new idea. "
     "The idea is explained in plain words, worked by hand with small numbers, written as a formula, planned in everyday language, and only then coded. "
     "Diagrams, named mistakes and self-check questions run all the way through.", "",
     f'{len(SHEETS)} notebooks · {total("code_cells")} runnable code cells · {total("figures")} diagrams · {total("mistakes")} named mistakes · {total("checks")} self-check questions', "",
     "## Start here: the learning order", "",
     "Work through them in order. Each one assumes the ones before it.", "",
     "| # | Sheet | You learn | Story world | Before you start | Open |", "|---|---|---|---|---|---|"]
for s in SHEETS:
    R.append(f'| {s["n"]} | [{s["title"].replace(" in One Picture", "")}]({s["file"]}) | {SHORT[s["n"]]} | {WORLD[s["n"]]} | {NEEDS[s["n"]]} | '
             f'[![Open in Colab]({BADGE})]({COLAB}{s["file"]}) |')
R += ["", "```", "01 Python -> 02 Maths -> 03 Statistics -> 04 Machine Learning -> 05 Deep Learning -> 06 Computer Vision", "                                                                  05 Deep Learning -> 07 NLP -> 08 Generative AI",
      "09 AI big picture: read any time after 01; it ties the others together", "```", "",
      "### Shorter routes", "",
      "| If you want | Read |", "|---|---|",
      "| to build with LLMs, RAG and agents quickly | 01, then 08, then 07 for what is under the hood |",
      "| classical machine learning for tabular data | 01, 02, 03, 04 |",
      "| statistics for analysis, A/B tests and interviews | 01, then 03 |",
      "| deep learning for images | 01, 02, 04 (sections 1 to 7), 05, 06 |",
      "| a map of the whole field before going deep | 09 first |", "",
      "## How the sheets work", "",
      "Every sheet is one story in which someone keeps asking for things, and each request needs one new idea. "
      "The idea is explained in plain words, worked by hand with small numbers, and then coded, with a diagram, a named mistake and a self-check question along the way.", "",
      "## Running the notebooks", "",
      "**In Colab.** Click a badge in the table above. The notebooks use only libraries Colab already has, and the diagrams are embedded, so there is nothing to install or upload.", "",
      "**On your machine.**", "", "```bash", f"git clone https://github.com/{REPO}.git", "cd ai-in-one-picture", "pip install -r requirements.txt", "jupyter lab", "```", "",
      "Run each notebook from the top. Every notebook is saved with its outputs, so you can also just read it.", "",
      "**What runs and what is shown for reading.** Sheets 01 to 04 and 09 run in full. Sheets 05 to 07 build everything in NumPy and scikit-learn; "
      "the PyTorch, Keras and Hugging Face equivalents are shown as code to read and are not executed. Sheet 08 needs no API key: it uses small labelled stand-ins for the language model and the embedding model, "
      "and real code for everything around them.", "",
      "## What is in the repository", "",
      "| Path | Contents |", "|---|---|",
      "| `01-...ipynb` to `09-...ipynb` | the nine sheets, with outputs |",
      "| `assets/` | every diagram as a standalone SVG, grouped by sheet |",
      "| `build/` | the sources the notebooks are generated from, and the scripts that build them |",
      "| `requirements.txt` | what to install to run them locally |",
      "| `LICENSE` | the MIT licence |", "",
      "## What each sheet covers", ""]
R += [f'- **{s["n"]}. {s["title"]}.** {s["gives"]}' for s in SHEETS]
R += ["", "## Conventions used throughout", "",
      "- A data table has one **row per example** and one **column per feature**. The exceptions are stated where they occur.",
      "- Random numbers are seeded, so you see the same output on every run.",
      "- Hand calculations are repeated in code and checked with `assert`.",
      "- Plots and diagrams share one dark colour scheme; a colour means the same thing across a sheet.", "",
      "## About", "",
      "Written and maintained by Vinit Kumar Sharma. The choice of topics follows widely used introductory courses in machine learning, deep learning and NLP so that nothing standard is missing; "
      "the stories, explanations, examples, code and diagrams here are original.", "",
      "Found a mistake or an unclear step? Open an issue with the sheet number and section.", "",
      "## Licence", "", "Released under the [MIT Licence](LICENSE). You may use, copy and adapt the material, including for teaching, provided the copyright notice is kept.", ""]
open(os.path.join(OUT, "README.md"), "w", encoding="utf-8").write("\n".join(R))
print("wrote README.md |", total("code_cells"), "code cells,", total("figures"), "diagrams,", total("mistakes"), "mistakes,", total("checks"), "checks")
