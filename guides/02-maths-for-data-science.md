# 02. Maths for Data Science in One Picture

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/02-maths-for-data-science.ipynb)

Notebook: [`02-maths-for-data-science.ipynb`](../02-maths-for-data-science.ipynb)

## What this sheet is

The linear algebra and calculus that machine learning is written in, with a first pass over probability and statistics, each tied to a question a stall owner would ask. It runs from linear systems to SVD, and from derivatives to Hessians, Taylor series and Lagrange multipliers.

- **Story world:** Fresh Press, Marco's juice stall. You become his numbers person.
- **Before you start:** Sheet 01, and school arithmetic.
- **Size:** 13 sections, 13 runnable code cells, 7 diagrams, 11 named mistakes, 6 self-check questions.
- **Good to know:** Code checks each hand result with an assert, then repeats it with NumPy or SciPy.

## How it teaches

Ideas in this sheet follow the same steps, in this order. A small idea may skip a step; none changes the order.

| Step | What you see | Why it is there |
|---|---|---|
| **A request** | Marco asks for something, in a yellow strip | the next idea appears only when the story needs it |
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

Every formula is first an arithmetic sum with two fruits and small dollar amounts: prices from two bills, a 3-4-5 order vector, the best price on a profit curve, 10,000 bank notes through a pen test.

## The path through the sheet

Each section opens with a request from Marco. The request is the reason the idea is needed.

| # | Marco asks | Idea it leads to |
|---|---|---|
| 1 | "Two bills, two fruits. What does each fruit cost?" | Systems of linear equations |
| 2 | "How do I write an order as numbers?" | Vectors, norms, dot product |
| 3 | "Price every order at once." | Matrices and matrix multiplication |
| 4 | "What does a matrix *do*?" | Linear transformations, determinant, rank, inverse |
| 5 | "Which direction matters most?" | Eigenvectors and PCA |
| 6 | "What price earns the most?" | Derivatives and optimisation |
| 7 | "Two knobs to tune, not one." | Partial derivatives, gradient, gradient descent |
| 8 | "Will it be busy if it rains?" | Probability, conditional probability, Bayes |
| 9 | "What should I expect to earn?" | Random variables, expectation, variance, distributions |
| 10 | "Did the new recipe really sell more?" | Sampling, estimation, hypothesis tests |
| 11 | "The manual is full of new words." | SVD, rank, null space, positive definite, least squares |
| 12 | "How do you know it is the best?" | Hessian, convexity, Taylor series, integrals, Lagrange multipliers |

## Sections

1. Systems of linear equations
2. Vectors: an order as a list of numbers
3. Matrices: many orders at once
4. What a matrix does
5. Eigenvectors and PCA
6. Derivatives: finding the best price
7. Many knobs: gradients and gradient descent
8. Probability: reasoning about what might happen
9. Random variables, expectation and distributions
10. Statistics: learning from a sample
11. More tools for vectors and matrices
12. More tools from calculus
13. Quick reference

## Plans before code

Each code cell is preceded by its steps in everyday language. The plans in this sheet:

- Recover the prices from the bills
- Measure and compare orders
- Price the whole order book
- See and undo a transformation
- Find the natural axes, then the main direction of some data
- Find the price with the highest profit
- Walk downhill on a two-knob function
- Turn the two stories into arithmetic
- Compute the summaries, then check them by simulation
- Estimate, bracket and test
- Check the vocabulary with numbers
- Shape, totals and constraints

## Diagrams

The diagrams are embedded in the notebook and also stored as SVG files in [`assets/02-maths/`](../assets/02-maths/).

| File | Shows | Take-away |
|---|---|---|
| `01-lines.svg` | Systems of equations as lines | Each bill allows a whole line of price pairs. Both bills are satisfied only where the lines meet. |
| `02-vectors.svg` | Vector as arrow, dot product as shadow | Cosine similarity is the dot product with both lengths divided out, so only the angle remains. |
| `03-transform.svg` | Matrix as a transformation of the unit square | The two coloured arrows are the matrix's columns: where the unit arrows land. A determinant of 0 means the square has been flattened. |
| `04-tangent.svg` | Derivative as tangent slope | Follow the slope uphill to maximise profit. Training a model follows the slope downhill to minimise error. |
| `05-events.svg` | Union, intersection and complement | The box is everything that can happen. Each rule of probability measures one shaded region. |
| `06-bayes.svg` | Bayes rule as a counting tree | The real notes are so numerous that even a 2% false-alarm rate produces more flags than all the fakes do. |
| `07-bell.svg` | Normal distribution with 68-95-99.7 bands | A value more than 3 standard deviations from the mean is rare enough to be worth a second look. |

## Named mistakes

Each is introduced where it bites, and all are collected with their cures in the sheet's quick-reference section.

- The Echo Bill
- The Swapped Entries
- Star for At
- Inverting to Solve
- Zero Slope Means Best
- The Giant Step
- The Flipped Condition
- Correlation Is Causation
- The p-Value Promise
- The Long Arrow
- The Flat-Spot Fallacy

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
