# 04. Machine Learning in One Picture

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/04-machine-learning.ipynb)

Notebook: [`04-machine-learning.ipynb`](../04-machine-learning.ipynb)

## What this sheet is

Classical machine learning end to end: preparing data, regression, classification, evaluation, diagnosis, trees and ensembles, clustering, PCA, anomaly detection, recommenders, reinforcement learning, shipping a model, and SMOTE, AdaBoost and matrix factorisation.

- **Story world:** QuickBite, a food-delivery app. You are its first machine learning engineer and Maya is your manager.
- **Before you start:** Sheets 01 to 03.
- **Size:** 18 sections, 31 runnable code cells, 17 diagrams, 10 named mistakes, 19 self-check questions.
- **Good to know:** The longest sheet. One synthetic order book runs through every section. XGBoost is optional; the notebook runs without it.

## How it teaches

Ideas in this sheet follow the same steps, in this order. A small idea may skip a step; none changes the order.

| Step | What you see | Why it is there |
|---|---|---|
| **A request** | Maya asks for something, in a yellow strip | the next idea appears only when the story needs it |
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

Three orders on a line, one gradient-descent step, a 100-order confusion matrix, a ten-order entropy split, six customers clustered, a five-stop street for reinforcement learning.

## The path through the sheet

Each section opens with a request from Maya. The request is the reason the idea is needed.

| # | Maya asks | Idea it leads to |
|---|---|---|
| 1 | "What can ML even do for us?" | The three kinds of learning |
| 2 | "Here is our order data. Is it usable?" | Splitting, scaling, encoding, pipelines |
| 3 | "Tell customers how long delivery will take." | Linear regression, cost, gradient descent |
| 4 | "It works on old orders and fails on new ones." | Overfitting and regularization |
| 5 | "Warn me if an order will be late: yes or no." | Logistic regression |
| 6 | "Your model is 90% accurate. Is that good?" | Precision, recall, F1, ROC |
| 7 | "It is still not good enough. What do we try next?" | Bias, variance, learning curves, tuning |
| 8 | "I need rules I can explain to support staff." | Decision trees and tree ensembles |
| 9 | "Are there other models worth a try?" | KNN, Naive Bayes, SVM, neural networks |
| 10 | "What kinds of customers do we have?" | Clustering |
| 11 | "Too many columns. Show it on one chart." | PCA |
| 12 | "Catch strange orders before we refund them." | Anomaly detection |
| 13 | "Suggest dishes each person will like." | Recommender systems |
| 14 | "Teach the rider app to pick good routes." | Reinforcement learning |
| 15 | "Now put it in front of real customers." | Explaining, saving, monitoring, fairness |
| 17 | "Should I care about SMOTE, AdaBoost and matrix factorisation?" | Three more tools |

## Sections

1. The three kinds of learning
2. Getting the data ready
3. Linear regression: predicting a number
4. Overfitting and regularization
5. Logistic regression: predicting yes or no
6. Is the classifier any good?
7. Diagnosing a model: what to try next
8. Decision trees and tree ensembles
9. Other models worth knowing
10. Clustering: finding groups nobody labelled
11. PCA: fewer columns, same picture
12. Anomaly detection: spotting the odd one out
13. Recommender systems
14. Reinforcement learning
15. Putting a model in front of customers
16. What has changed since the classic courses
17. Three more tools
18. Quick reference

## Plans before code

Each code cell is preceded by its steps in everyday language. The plans in this sheet:

- Make a practice order book
- Lock the exam papers away
- Put a column on a common scale
- Write the recipe card once
- Give a line a score
- Let the computer find the line
- Race three step sizes
- One prediction from several features
- Train the real model and grade it
- Bend the line three ways
- Tame the wild curve
- From a score to a probability, then train
- The real late-order model
- Count the four kinds of outcome
- Turn the threshold dial
- Would more data help?
- Tune honestly
- Pick the best question to ask
- One tree against a team of trees
- Line up the alternatives
- Two moves, repeated
- How many groups?
- Squeeze six columns into two
- Learn what normal looks like, flag the unlikely
- Learn tastes and dish features together
- Work out the best move at every stop
- Explain it, save it, set its threshold
- Try all three

## Diagrams

The diagrams are embedded in the notebook and also stored as SVG files in [`assets/04-machine-learning/`](../assets/04-machine-learning/).

| File | Shows | Take-away |
|---|---|---|
| `01-kinds.svg` | Three kinds of machine learning | Sections 3 to 9 are supervised, 10 to 12 unsupervised, 13 mixes both, 14 is reinforcement learning. |
| `02-dataprep.svg` | Data split and preparation pipeline | The order matters: split before computing anything, so the test set stays unseen. |
| `03-training-loop.svg` | Supervised training loop | The same loop trains linear regression, logistic regression and neural networks. Only the model and the cost change. |
| `04-bowl.svg` | Gradient descent on a cost curve | Each step moves against the slope. The slope shrinks near the bottom, so the steps shrink too, even with a fixed learning rate. |
| `05-sigmoid.svg` | Sigmoid curve with decision boundary | Large positive scores flatten towards 1, large negative scores towards 0. The threshold 0.5 can be moved (section 6). |
| `06-confusion.svg` | Confusion matrix with precision and recall | Precision looks down a column (the alarms). Recall looks across a row (the truly late orders). |
| `07-prvenn.svg` | Precision and recall as a Venn diagram | Both metrics have the same top line, the overlap. They differ only in which circle they divide by. |
| `08-diagnose.svg` | Bias and variance diagnosis flow | Two gaps tell you what is wrong: baseline to training (bias) and training to validation (variance). |
| `09-darts.svg` | Bias and variance targets | The centre is the truth. Each dot is the same model trained on a different sample of data. |
| `10-tree.svg` | Decision tree split with entropy | A split is good when the groups underneath are less mixed than the group above. |
| `11-ensembles.svg` | Bagging versus boosting | Bagging mainly cuts variance (jumpiness). Boosting mainly cuts bias (systematic misses). |
| `12-network.svg` | Neural network layers | Every line is a weight. Training adjusts all of them at once with gradient descent and backpropagation. |
| `13-kmeans.svg` | K-means loop | Each round can only lower the average distance to the centres, so the loop always ends. |
| `14-bell.svg` | Bell curve with anomaly thresholds | The flagged zones are where the density p(x) falls below the threshold epsilon: more than 3 standard deviations from the mean here. |
| `15-recommender.svg` | Recommender rating and retrieval-ranking | The prediction is a dot product again. Retrieval keeps the expensive ranking model away from most of the catalogue. |
| `16-rl.svg` | Reinforcement learning loop and street example | The policy is the row of arrows: one best action per state. Q-values are how it is found. |
| `17-lifecycle.svg` | Machine learning project lifecycle | Most of the work after launch is in the loop at the bottom. The engineering around it is called MLOps. |

## Named mistakes

Each is introduced where it bites, and all are collected with their cures in the sheet's quick-reference section.

- The Peeking Trap
- The Unscaled Race
- The Wrong Ruler
- The 90% Mirage
- Collecting Data on Faith
- Tuning on the Test Set
- The Bottomless Tree
- The Unlucky Start
- The Bent Bell
- The Synthetic Leak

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
