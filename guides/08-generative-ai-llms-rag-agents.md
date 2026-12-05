# 08. Generative AI in One Picture

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/08-generative-ai-llms-rag-agents.ipynb)

Notebook: [`08-generative-ai-llms-rag-agents.ipynb`](../08-generative-ai-llms-rag-agents.ipynb)

## What this sheet is

Large language models and how to build with them: next-token prediction, sampling, cost, prompting, hallucination and grounding, embeddings and vector search, RAG, hybrid search and reranking, retrieval metrics, tool use, agents, MCP, skills, context engineering, fine-tuning and LoRA, evaluation and safety.

- **Story world:** HomeTech, a home-appliance company. Sofia runs support and wants an assistant called Milo.
- **Before you start:** Sheet 07 helps; sheet 01 is enough to follow the code.
- **Size:** 14 sections, 12 runnable code cells, 8 diagrams, 10 named mistakes, 2 self-check questions.
- **Good to know:** No API key is needed. A language model and an embedding model are replaced by small, clearly labelled stand-ins, while the chunking, retrieval, fusion, prompt building, tool loop, agent loop and evaluation code is the real logic. A real API call is shown for reading.

## How it teaches

Ideas in this sheet follow the same steps, in this order. A small idea may skip a step; none changes the order.

| Step | What you see | Why it is there |
|---|---|---|
| **A request** | Sofia asks for something, in a yellow strip | the next idea appears only when the story needs it |
| **In plain words** | the idea with no jargon, usually with an everyday comparison | you can explain it to someone else before seeing any symbol |
| **By hand** | the same idea with numbers small enough for mental arithmetic | the formula that follows is a summary of something you already did |
| **The formula** | the arithmetic rewritten in symbols, every symbol named | notation stops being a barrier |
| **Why this, and the alternatives** | one other method tried or compared, and when it would be better | you learn to choose, not only to apply |
| **The plan, in plain words** | numbered steps before each code cell | you know what the code will do before reading it |
| **Code** | the long way first, then the library shortcut, with a check that they agree | the shortcut is never magic |
| **A diagram or plot** | drawn to answer one stated question | pictures carry structure that prose cannot |
| **A named mistake** | the trap, a memorable name, and the cure | mistakes with names are easier to spot in your own work |
| **Check yourself** | a question with the answer folded away | you find out whether it stuck before moving on |

### What is worked by hand here

Softmax over three next tokens at three temperatures, the cost of one support answer, cosine similarity of three vectors, reciprocal rank fusion of two rankings, a two-step agent trace, LoRA's parameter count.

## The path through the sheet

Each section opens with a request from Sofia. The request is the reason the idea is needed.

| # | Sofia asks | Idea it leads to |
|---|---|---|
| 1 | "What is this thing, really?" | The large language model: tokens and next-token prediction |
| 2 | "Why does it answer differently each time?" | Sampling: temperature, top-k, top-p |
| 3 | "Where did it learn all this, and what does it cost?" | Pretraining, context window, token pricing |
| 4 | "It rambles. Make it answer properly." | Prompting |
| 5 | "It made up a warranty policy!" | Hallucination, and grounding answers in sources |
| 6 | "Find the right page of the manual." | Embeddings and vector search |
| 7 | "Answer from our manual, and say where from." | Retrieval-augmented generation (RAG) |
| 8 | "Retrieval misses things." | Hybrid search, reranking, and measuring retrieval |
| 9 | "Let it check an order." | Tools (function calling) |
| 10 | "Let it handle a whole case by itself." | Agents, memory, MCP, skills, context engineering |
| 11 | "Should we train our own?" | Prompting or RAG or fine-tuning |
| 12 | "Is it safe to put in front of customers?" | Evaluation, guardrails, prompt injection |

## Sections

1. What a large language model is
2. Why answers vary: sampling
3. Where it came from, and what it costs
4. Prompting: asking well
5. Hallucination and grounding
6. Embeddings and vector search
7. Retrieval-augmented generation (RAG)
8. Better retrieval, and measuring it
9. Tools: letting the model act
10. Agents
11. Prompt, retrieve, or fine-tune?
12. Evaluation and safety
13. Beyond text
14. Quick reference

## Plans before code

Each code cell is preceded by its steps in everyday language. The plans in this sheet:

- Predict, pick, append, repeat
- See temperature reshape the odds
- Estimate tokens and cost
- Assemble a prompt from parts
- Build a small searchable manual
- An open-book answer, end to end
- Add keyword search, fuse, and measure
- Describe two tools and run one round trip
- Run the two-step warranty case as a loop
- Count what LoRA saves
- A tiny regression test for the assistant

## Diagrams

The diagrams are embedded in the notebook and also stored as SVG files in [`assets/08-generative-ai/`](../assets/08-generative-ai/).

| File | Shows | Take-away |
|---|---|---|
| `01-nexttoken.svg` | Next-token prediction loop | A 200-word answer is a few hundred trips round this loop. |
| `02-prompt.svg` | Parts of a prompt | Stable parts (role, rules, long context) go first, so they can be cached; the changing question goes last. |
| `03-rag.svg` | RAG pipeline | The model answers from text placed in front of it, not from memory. Updating knowledge means updating the index. |
| `04-relevant.svg` | Recall and precision of retrieval as a Venn diagram | The model can only answer from what was retrieved, so recall comes first. Reranking then removes the noise. |
| `05-hybrid.svg` | Hybrid search with reranking | Wide and cheap first, narrow and careful second: the same funnel as recommender systems. |
| `06-tools.svg` | Tool calling sequence | The model never touches the order system. It can only ask, and your code decides whether to do it. |
| `07-agent.svg` | Agent loop | Tools, memory, plans and sub-agents all hang off this one loop. |
| `08-ladder.svg` | Prompting, RAG, tools, fine-tuning ladder | Most assistants that work well are a good prompt plus retrieval plus a few tools. |

## Named mistakes

Each is introduced where it bites, and all are collected with their cures in the sheet's quick-reference section.

- The Oracle Assumption
- Temperature Zero Means Correct
- The Mind-Reading Prompt
- Trusting the Confident Tone
- Mixing Embedding Models
- Blaming the Model for the Retriever
- Tuning by Vibes
- The Unchecked Call
- The Runaway Loop
- Instructions in the Data

## How to study it

1. Read the request and the plain-words explanation. Stop and say it back in your own words.
2. Do the hand calculation on paper before reading the worked version.
3. Read the plan, then predict what the code cell will print. Run it and compare.
4. Change one number in the cell and predict the effect before running it again.
5. Answer "Check yourself" without scrolling up. Open the answer only after committing to one.
6. At the end, cover the right-hand column of the named-mistakes table and recall each cure.

## Running it

- **Colab:** use the badge above. Nothing to install.
- **Locally:** `pip install -r requirements.txt`, then open the notebook in Jupyter or VS Code and run all cells from the top.
