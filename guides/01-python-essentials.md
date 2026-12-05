# 01. Python in One Picture

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/01-python-essentials.ipynb)

Notebook: [`01-python-essentials.ipynb`](../01-python-essentials.ipynb)

## What this sheet is

Enough Python to read and write every other sheet: values, containers, loops, functions, classes, files, a first look at NumPy and pandas, and the smaller pieces met in other people's code (properties, closures, regular expressions, async).

- **Story world:** Corner Library, a small lending library run by your aunt Elena. You move her paper ledger into Python.
- **Before you start:** Nothing. This is the starting point.
- **Size:** 14 sections, 13 runnable code cells, 7 diagrams, 12 named mistakes, 8 self-check questions.
- **Good to know:** Every code cell runs with the standard library plus NumPy and pandas. There are no formulas; 'by hand' means tracing execution.

## How it teaches

Ideas in this sheet follow the same steps, in this order. A small idea may skip a step; none changes the order.

| Step | What you see | Why it is there |
|---|---|---|
| **A request** | Elena asks for something, in a yellow strip | the next idea appears only when the story needs it |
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

Tracing: you follow what the computer will do on paper (which label points where, what a loop adds up) before running it.

## The path through the sheet

Each section opens with a request from Elena. The request is the reason the idea is needed.

| # | Elena asks | Idea it leads to |
|---|---|---|
| 1 | "Write down one book." | Names, values and types |
| 2 | "Print a neat label for it." | Strings and f-strings |
| 3 | "Now keep all my books." | Lists, tuples, dictionaries, sets |
| 4 | "Is this book overdue? Fine every late one." | `if`, `for`, `while`, comprehensions |
| 5 | "I do that sum every day. Do not make me repeat it." | Functions |
| 6 | "A member typed 'ten' for the days." | Errors and exceptions |
| 7 | "Remember everything when the computer restarts." | Files, JSON, `pathlib` |
| 8 | "Books and members each have their own rules." | Classes and dataclasses |
| 9 | "I have ten thousand books now." | Iterators, generators, built-in tools |
| 10 | "Log every loan without rewriting every function." | Decorators and context managers |
| 11 | "Someone else will maintain this." | Type hints, modules, environments |
| 12 | "Give me totals by month." | First taste of NumPy and pandas |
| 13 | "What is this symbol in other people's code?" | Properties, class methods, closures, regular expressions, async |

## Sections

1. Names, values and types
2. Strings: working with text
3. Containers: keeping many things
4. Decisions and repetition
5. Functions: name a job, reuse it
6. Errors: when things go wrong
7. Files: remembering between runs
8. Classes: your own kinds of thing
9. Big data, little memory
10. Wrapping behaviour: decorators and context managers
11. Code that other people can maintain
12. First taste of NumPy and pandas
13. The rest of the toolbox
14. Quick reference

## Plans before code

Each code cell is preceded by its steps in everyday language. The plans in this sheet:

- Describe one book, then lend a copy
- Make a shelf label
- Build the shelf, the stock book and the member list
- Work out the fines
- Turn the fine rule into a function
- Read the days safely
- Save the stock book and load it back
- Model books and members
- Count ten thousand loans without holding them all
- Add logging and timing without touching the function body
- Add hints and a test
- Fines for every loan, then totals by month
- Twelve small pieces, one cell

## Diagrams

The diagrams are embedded in the notebook and also stored as SVG files in [`assets/01-python/`](../assets/01-python/).

| File | Shows | Take-away |
|---|---|---|
| `01-labels.svg` | Names as labels on values | Assignment never copies. It only decides which value a name points to. |
| `02-containers.svg` | List, tuple, dict and set | Choosing the container first usually makes the rest of the code short. |
| `03-setops.svg` | Set operations as Venn diagrams | The left circle is January's borrowers and the right circle February's. Each operator keeps a different region. |
| `04-loop.svg` | For loop flow | Indentation decides what is inside the loop: everything pushed in under the for line. |
| `05-function.svg` | Function call | Write the steps once inside the function; every call reuses them. |
| `06-tryflow.svg` | Try, except, else, finally | Catch the narrowest error you can name. Anything unexpected should still be loud. |
| `07-classes.svg` | Class, objects and inheritance | One blueprint, many objects. A subclass reuses the blueprint and changes only what differs. |

## Named mistakes

Each is introduced where it bites, and all are collected with their cures in the sheet's quick-reference section.

- The Shared Label
- The Off-by-One Slice
- The Missing Key
- The Loop That Never Ends
- The Sticky Default
- The Silent Swallow
- The File Left Open
- The Forgotten self
- The Used-Up Generator
- The Global Install
- The Hidden Loop
- The Blocking Wait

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
