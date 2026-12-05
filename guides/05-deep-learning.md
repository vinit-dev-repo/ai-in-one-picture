# 05. Deep Learning in One Picture

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/05-deep-learning.ipynb)

Notebook: [`05-deep-learning.ipynb`](../05-deep-learning.ipynb)

## What this sheet is

Neural networks from one neuron to a trained digit reader: layers, activations, forward and backward propagation, optimisers, initialisation, regularisation, tuning, the family of architectures, and warm-up schedules, 1D convolution, embeddings and VAEs.

- **Story world:** A postal sorting office. Mr. Rossi wants a machine that reads handwritten postal-code digits.
- **Before you start:** Sheets 01, 02 and 04.
- **Size:** 16 sections, 13 runnable code cells, 7 diagrams, 8 named mistakes, 3 self-check questions.
- **Good to know:** The network is written from scratch in NumPy, including backpropagation with a gradient check, so nothing is hidden. PyTorch and Keras versions are shown for reading and are not executed.

## How it teaches

Ideas in this sheet follow the same steps, in this order. A small idea may skip a step; none changes the order.

| Step | What you see | Why it is there |
|---|---|---|
| **A request** | Rossi asks for something, in a yellow strip | the next idea appears only when the story needs it |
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

One neuron on two pixels, a three-neuron XOR network, a one-weight backpropagation, three momentum updates, a five-unit dropout mask.

## The path through the sheet

Each section opens with a request from Rossi. The request is the reason the idea is needed.

| # | Rossi asks | Idea it leads to |
|---|---|---|
| 1 | "What is the smallest piece of this machine?" | The neuron |
| 2 | "One neuron keeps failing on a simple pattern." | Hidden layers and non-linearity |
| 3 | "What goes between the layers?" | Activation functions |
| 4 | "Run 1,800 envelopes through it at once." | Forward propagation and shapes |
| 5 | "How do we score its answers?" | Softmax and cross-entropy loss |
| 6 | "How does it learn from a mistake?" | Backpropagation |
| 7 | "Training is slow." | Mini-batches, momentum, Adam, learning-rate schedules |
| 8 | "Deeper networks refuse to train." | Initialisation, normalisation, residual connections |
| 9 | "Perfect on old envelopes, poor on new ones." | Regularisation: weight decay, dropout, early stopping |
| 10 | "What do we try next?" | Tuning and diagnosis |
| 11 | "Is this the only kind of network?" | The family of architectures |
| 12 | "Now use the real tools." | PyTorch and Keras |
| 13 | "What are warm-up, Conv1D, embeddings and a VAE?" | A few more pieces |

## Sections

1. The neuron
2. Why one neuron is not enough
3. Activation functions
4. Forward propagation: all envelopes at once
5. Scoring the answers: softmax and cross-entropy
6. Backpropagation: learning from a mistake
1. The one-weight example
5. Gradient check on one weight
7. Training faster
8. Making deep networks trainable
9. Regularisation: generalising to new envelopes
10. What to try next
11. The family of architectures
12. The real tools
13. A few more pieces
14. Quick reference

## Plans before code

Each code cell is preceded by its steps in everyday language. The plans in this sheet:

- One neuron, two inputs
- Solve XOR with three neurons
- Compare the curves and their slopes
- Push a batch through two layers
- Probabilities and loss
- Backprop on the one-weight example, then on the digit network
- Train the digit network with mini-batches and Adam
- Watch a signal travel through 30 layers
- See overfitting, then early stopping
- Search the learning rate on a log scale
- Final score on the test set
- Four checks and one curve

## Diagrams

The diagrams are embedded in the notebook and also stored as SVG files in [`assets/05-deep-learning/`](../assets/05-deep-learning/).

| File | Shows | Take-away |
|---|---|---|
| `01-neuron.svg` | A single neuron | A network is many of these, arranged in layers, with every weight learned from examples. |
| `02-xor.svg` | XOR network | The hidden layer invents two new features. In those features, the answer is a simple weighted sum. |
| `03-backprop.svg` | Forward and backward passes | Backpropagation reuses the values saved on the way forward, which is why one backward pass costs about the same as one forward pass. |
| `04-minibatch.svg` | Mini-batch training loop | Many cheap, slightly noisy steps beat one expensive exact step. |
| `05-dropout.svg` | Dropout | No unit can depend on a particular partner, so each one has to carry useful information itself. |
| `06-lrate.svg` | Learning rate too small, right, too large | The curve is the loss and the dots are successive weights. Tune the learning rate before anything else. |
| `07-families.svg` | Neural network architecture families | Choosing an architecture is choosing which structure in the data to build in instead of learn. |

## Named mistakes

Each is introduced where it bites, and all are collected with their cures in the sheet's quick-reference section.

- The Linear Sandwich
- The Shape Surprise
- The Exploding Exponent
- Trusting Untested Gradients
- The Unshuffled Deck
- The Symmetry Trap
- Dropout at Exam Time
- The Cold Start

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
