# 09. Artificial Intelligence in One Picture

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/09-ai-big-picture.ipynb)

Notebook: [`09-ai-big-picture.ipynb`](../09-ai-big-picture.ipynb)

## What this sheet is

The parts of AI that are not machine learning, and the questions around all of it: search and A*, minimax, constraint satisfaction, rules and knowledge, Q-learning, genetic algorithms, responsible AI, and logic, value iteration, policy gradients, Monte Carlo tree search and adversarial examples.

- **Story world:** A college campus with a lunch-box delivery robot called Pico, and Professor Chen who wants it clever.
- **Before you start:** Sheet 01. Reading it after 04 and 08 shows how the pieces connect.
- **Size:** 10 sections, 9 runnable code cells, 5 diagrams, 4 named mistakes, 3 self-check questions.
- **Good to know:** Everything runs on NumPy. The robot's campus is a 7x10 grid used by three different sections.

## How it teaches

Ideas in this sheet follow the same steps, in this order. A small idea may skip a step; none changes the order.

| Step | What you see | Why it is there |
|---|---|---|
| **A request** | Professor asks for something, in a yellow strip | the next idea appears only when the story needs it |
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

Two frontier nodes ranked by A*, a four-leaf minimax tree, a three-delivery schedule, three rules chained, one Q-learning update, a selection-rate ratio.

## The path through the sheet

Each section opens with a request from Professor. The request is the reason the idea is needed.

| # | Professor asks | Idea it leads to |
|---|---|---|
| 1 | "What counts as AI, and where does ML fit?" | The map of the field |
| 2 | "Get from the canteen to the library." | Search: BFS, DFS, uniform-cost, A* |
| 3 | "A second robot is competing for the same lift." | Adversarial search: minimax and alpha-beta |
| 4 | "Schedule six deliveries without clashes." | Constraint satisfaction |
| 5 | "It should know that a low battery means go and charge." | Knowledge and logical rules |
| 6 | "Nobody can write a rule for every corridor." | Reinforcement learning: Q-learning |
| 7 | "Find a good route order when there are too many to try." | Evolutionary and local search |
| 8 | "Is it fair, safe and accountable?" | Responsible AI |
| 9 | "What will the examiner ask?" | Logic, value iteration, policy gradients, MCTS, adversarial examples |

## Sections

1. The map of the field
2. Search: finding a path
3. When someone is playing against you
4. Constraint satisfaction
5. Knowledge and rules
6. Learning from reward
7. Too many options to try
8. Responsible AI
9. Six more ideas worth knowing
10. Quick reference

## Plans before code

Each code cell is preceded by its steps in everyday language. The plans in this sheet:

- Search the campus two ways and compare the effort
- Minimax, then the same with pruning
- Schedule six deliveries in three slots
- Apply rules until nothing new follows
- Let the robot learn the campus by trial and error
- Breed a short delivery round
- Check a model's outcomes by group
- Prove, plan, learn and attack

## Diagrams

The diagrams are embedded in the notebook and also stored as SVG files in [`assets/09-ai/`](../assets/09-ai/).

| File | Shows | Take-away |
|---|---|---|
| `01-nested.svg` | AI, machine learning, deep learning and generative AI as nested circles | Generative AI is a kind of deep learning, which is a kind of machine learning, which is one part of AI. Much of AI is none of the three. |
| `02-map.svg` | Map of artificial intelligence | Machine learning is the largest part of AI today, and not the whole of it. Agents combine the left side with the right. |
| `03-search.svg` | Generic search loop | h is the heuristic: an honest guess of the distance still to go. |
| `04-minimax.svg` | Minimax tree with pruning | The best move is the one whose worst case is least bad. Pruning skips branches that cannot change it. |
| `05-qlearn.svg` | Q-learning loop | The same update, with a neural network in place of the table, is deep Q-learning. |

## Named mistakes

Each is introduced where it bites, and all are collected with their cures in the sheet's quick-reference section.

- The Optimistic-Looking Pessimist
- Rewarding the Wrong Thing
- The Average That Hides
- The Greedy Rut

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
