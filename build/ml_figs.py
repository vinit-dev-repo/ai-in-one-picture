"""Concept diagrams for the ML cheat sheet. Each function returns (svg_text, caption, alt)."""
import math
from svgkit import Svg, INK, SOFT, MUTED, RULE, SAND, ROSE, TEAL, KINDS

W = 980
BLUE_L, ORANGE_L, AQUA_L = "#338ced", "#e76624", "#00a888"


def kinds():
    s = Svg(W, 300, "The three kinds of machine learning", "Supervised learning learns from examples with answers, unsupervised from examples alone, reinforcement from actions and a score.")
    s.box(24, 56, 300, 108, "Supervised", ["You give: examples with answers", "It learns: input to answer", "QuickBite: delivery time, late or not"], "blue")
    s.box(340, 56, 300, 108, "Unsupervised", ["You give: examples only", "It learns: hidden groups and oddities", "QuickBite: customer types, odd orders"], "teal")
    s.box(656, 56, 300, 108, "Reinforcement", ["You give: a world and a score", "It learns: what to do in each situation", "QuickBite: a rider choosing routes"], "rose")
    s.arrow([(104, 164), (104, 206)]); s.arrow([(244, 164), (244, 206)])
    s.box(24, 208, 144, 66, "Regression", ["predicts a number"], "slate")
    s.box(180, 208, 144, 66, "Classification", ["predicts a category"], "slate")
    s.arrow([(400, 164), (400, 206)]); s.arrow([(556, 164), (556, 206)])
    s.box(340, 208, 120, 66, "Clustering", ["finds groups"], "slate")
    s.box(472, 208, 168, 66, "Anomaly detection", ["finds odd ones"], "slate")
    s.arrow([(806, 164), (806, 206)])
    s.box(656, 208, 300, 66, "Policy", ["a rule: in this state, take this action"], "slate")
    return s.render(), "Sections 3 to 9 are supervised, 10 to 12 unsupervised, 13 mixes both, 14 is reinforcement learning.", "Three kinds of machine learning"


def dataprep():
    s = Svg(W, 372, "Split first, then prepare inside a pipeline", "All orders are split into training, validation and test sets. A pipeline fills blanks, scales numbers, encodes words and fits the model using the training set only.")
    s.box(24, 58, 190, 84, "All orders", ["600 rows", "features and answers"], "slate")
    s.arrow([(214, 100), (268, 100)], "split", 1)
    s.box(270, 58, 220, 84, "Training set, 60%", ["fits the parameters", "the textbook"], "blue")
    s.box(504, 58, 220, 84, "Validation set, 20%", ["chooses models and settings", "the mock exams"], "sand")
    s.box(738, 58, 218, 84, "Test set, 20%", ["one final honest score", "the real exam, opened once"], "rose")
    s.group(24, 168, 932, 122, "A pipeline: one recipe, learned from the training set")
    s.box(44, 198, 196, 74, "Fill the blanks", ["median of each column"], "teal")
    s.arrow([(240, 235), (276, 235)], badge=2)
    s.box(278, 198, 196, 74, "Scale the numbers", ["subtract mean, divide by sd"], "teal")
    s.arrow([(474, 235), (510, 235)], badge=3)
    s.box(512, 198, 196, 74, "Encode the words", ["one 0/1 column per category"], "teal")
    s.arrow([(708, 235), (744, 235)], badge=4)
    s.box(746, 198, 192, 74, "Fit the model", ["learn the weights"], "blue")
    s.arrow([(380, 142), (380, 166)])
    s.note(24, 304, 932, 50, "The rule that prevents the Peeking Trap", ["fit() learns medians, means and weights from TRAIN only. predict() replays the same steps on validation and test."])
    return s.render(), "The order matters: split before computing anything, so the test set stays unseen.", "Data split and preparation pipeline"


def training_loop():
    s = Svg(W, 318, "How a supervised model learns", "Training examples go into the model, predictions are compared with the true answers by a cost function, and gradient descent nudges the parameters. The loop repeats until the cost stops falling.")
    s.box(24, 70, 200, 92, "Training orders", ["x: distance of each order", "y: the real delivery time"], "slate")
    s.arrow([(224, 116), (286, 116)], "feed x", 1)
    s.box(288, 70, 200, 92, "Model", ["f(x) = w x + b", "w and b start as guesses"], "blue")
    s.arrow([(488, 116), (550, 116)], "predict", 2)
    s.box(552, 70, 180, 92, "Predictions", ["one guess per order"], "blue")
    s.arrow([(732, 116), (774, 116)], badge=3)
    s.box(776, 70, 180, 92, "Cost J", ["average squared miss", "against the real y"], "rose")
    s.arrow([(866, 162), (866, 240), (690, 240)], "how wrong, and in which direction", label_at=(778, 268))
    s.box(388, 200, 300, 84, "Gradient descent", ["nudge w and b a small step downhill", "step size = learning rate alpha"], "sand")
    s.arrow([(388, 242), (330, 242), (330, 164)], "repeat", 4, label_at=(300, 214))
    s.text(24, 222, "Stop when the cost stops falling.", size=13, fill=MUTED)
    s.text(24, 242, "What is left is a trained model:", size=13, fill=MUTED)
    s.text(24, 262, "the best w and b it could find.", size=13, fill=MUTED)
    return s.render(), "The same loop trains linear regression, logistic regression and neural networks. Only the model and the cost change.", "Supervised training loop"


def bowl():
    s = Svg(W, 340, "Gradient descent: walking downhill on the cost curve", "A U-shaped cost curve with dots stepping from a high starting point down to the minimum, with large steps where the slope is steep and small steps where it is flat.")
    x0, y0, sx, sy = 300, 292, 62, 14.5                       # curve J = (w-3)^2 drawn over w in 0..6
    pts = [(x0 + sx * d, y0 - sy * d * d) for d in [i / 20 for i in range(-78, 79)]]
    s.line(60, y0, 560, y0, stroke=MUTED); s.text(560, y0 + 18, "weight w", size=12, fill=MUTED, anchor="end")
    s.text(560, 70, "cost J is the height of the curve", size=12, fill=MUTED, anchor="end")
    s.path(pts, BLUE_L, 1.8)
    P = [(x0 + sx * d, y0 - sy * d * d) for d in [-3.7, -2.1, -1.15, -0.6, -0.25]]
    for k, (a, b) in enumerate(zip(P, P[1:])):
        s.hop((a[0] + 3, a[1] - 7), (b[0] - 2, b[1] - 8), lift=[10, 16, 12, 9][k])
    for k, p in enumerate(P):
        s.dot(p[0], p[1], 4.5, fill=SAND)
    s.text(P[0][0] - 6, P[0][1] - 26, "start: a first guess", size=12, fill=SOFT)
    s.text(P[1][0] - 14, P[1][1] + 20, "steep slope, big step", size=12, fill=SOFT, anchor="end")
    s.text(x0 + 16, y0 - 12, "minimum: best w", size=12, weight=700, fill=INK)
    s.box(610, 62, 346, 76, "Step size too small", ["Correct, but thousands of tiny steps"], "slate")
    s.box(610, 150, 346, 76, "Step size about right", ["Cost falls every step, then flattens"], "green")
    s.box(610, 238, 346, 76, "Step size too large", ["Jumps over the valley; cost rises"], "rose")
    return s.render(), "Each step moves against the slope. The slope shrinks near the bottom, so the steps shrink too, even with a fixed learning rate.", "Gradient descent on a cost curve"


def sigmoid():
    s = Svg(W, 330, "The sigmoid turns a score into a probability", "An S-shaped curve from 0 to 1. At score zero the probability is 0.5, which is the decision boundary. A score of 1 gives probability 0.73.")
    ox, oy, sx, sy = 400, 282, 52, 210                         # z in -6..6, p in 0..1
    X = lambda z: ox + sx * z
    Y = lambda p: oy - sy * p
    s.line(X(-6), oy, X(6), oy, stroke=MUTED); s.line(X(-6), Y(1), X(6), Y(1), stroke=RULE)
    s.line(X(-6), Y(0.5), X(6), Y(0.5), stroke=RULE); s.line(X(0), oy, X(0), Y(1) - 6, stroke=TEAL, sw=1.5)
    s.path([(X(z / 10), Y(1 / (1 + math.exp(-z / 10)))) for z in range(-60, 61)], ORANGE_L, 1.8)
    for z in (-6, -3, 0, 3, 6):
        s.text(X(z), oy + 18, str(z), size=12, fill=MUTED, anchor="middle")
    s.text(X(6), oy + 36, "score z = w . x + b", size=12, fill=MUTED, anchor="end")
    for p in (0, 0.5, 1):
        s.text(X(-6) - 8, Y(p) + 4, f"{p:g}", size=12, fill=MUTED, anchor="end")
    s.text(X(0) + 8, Y(1) + 8, "decision boundary: z = 0", size=12, weight=700, fill=INK)
    s.text(X(-3.2), Y(0.5) - 12, "predict on time", size=13, fill=SOFT, anchor="middle")
    s.text(X(3.6), Y(0.5) + 22, "predict late", size=13, fill=SOFT, anchor="middle")
    p1 = 1 / (1 + math.exp(-1))
    s.dot(X(1), Y(p1), 5.5, fill=SAND)
    s.text(X(1) + 12, Y(p1) + 16, "6 km order: z = 1, p = 0.73", size=12, fill=SOFT)
    s.box(742, 62, 214, 108, "Read it as", ["p = chance of 'late'", "p >= 0.5  ->  say late", "p < 0.5   ->  say on time"], "slate")
    return s.render(), "Large positive scores flatten towards 1, large negative scores towards 0. The threshold 0.5 can be moved (section 6).", "Sigmoid curve with decision boundary"


def confusion():
    s = Svg(W, 356, "The confusion matrix: four kinds of outcome", "A two by two grid. Of 10 truly late orders, 6 were flagged (true positives) and 4 missed (false negatives). Of 90 on-time orders, 2 were flagged (false positives) and 88 were not (true negatives).")
    gx, gy, cw, ch = 250, 96, 230, 96
    s.text(gx + cw / 2, gy - 12, "Model said: late", size=13, weight=700, fill=INK, anchor="middle")
    s.text(gx + cw * 1.5, gy - 12, "Model said: on time", size=13, weight=700, fill=INK, anchor="middle")
    s.text(gx - 14, gy + ch / 2, "Really late", size=13, weight=700, fill=INK, anchor="end")
    s.text(gx - 14, gy + ch / 2 + 18, "10 orders", size=12, fill=MUTED, anchor="end")
    s.text(gx - 14, gy + ch * 1.5, "Really on time", size=13, weight=700, fill=INK, anchor="end")
    s.text(gx - 14, gy + ch * 1.5 + 18, "90 orders", size=12, fill=MUTED, anchor="end")
    cells = [(0, 0, "6", "True positive", "caught", "green"), (1, 0, "4", "False negative", "missed", "rose"),
             (0, 1, "2", "False positive", "false alarm", "orange"), (1, 1, "88", "True negative", "correctly left alone", "slate")]
    for cx, cy, n, name, plain, kind in cells:
        x, y = gx + cx * cw, gy + cy * ch
        fill, stroke = KINDS[kind]
        s.rect(x + 3, y + 3, cw - 6, ch - 6, fill, stroke)
        s.text(x + 22, y + 58, n, size=34, weight=700, fill=INK)
        s.text(x + 84, y + 42, name, size=14, weight=700, fill=INK)
        s.text(x + 84, y + 62, plain, size=13, fill=SOFT)
    s.box(736, 96, 220, 90, "Recall = 6 / 10 = 0.60", ["Read across the top row:", "late orders that were caught"], "blue")
    s.box(24, 300, 440, 44, "Precision = 6 / 8 = 0.75   (read down the left column)", [], "blue")
    s.box(736, 198, 220, 90, "Accuracy = 94 / 100", ["Both green and grey cells", "hides the 4 misses"], "slate")
    s.arrow([(gx + cw / 2, gy + 2 * ch + 2), (gx + cw / 2, 298)])
    s.arrow([(gx + 2 * cw + 2, gy + ch / 2), (734, gy + ch / 2)])
    return s.render(), "Precision looks down a column (the alarms). Recall looks across a row (the truly late orders).", "Confusion matrix with precision and recall"


def diagnose():
    s = Svg(W, 372, "Diagnose before you fix", "A decision flow. If training error is far above the baseline the model has high bias. If validation error is far above training error it has high variance. Each has its own list of fixes.")
    s.box(24, 62, 250, 78, "Measure three numbers", ["baseline, training error,", "validation error"], "slate")
    s.arrow([(274, 101), (322, 101)], badge=1)
    s.box(324, 62, 290, 78, "Training error far above baseline?", ["the model cannot even fit", "the data it has seen"], "blue")
    s.arrow([(614, 101), (682, 101)], "yes")
    s.box(684, 62, 272, 78, "High bias (underfitting)", ["add features, add polynomial terms,", "bigger model, smaller lambda"], "orange")
    s.arrow([(469, 140), (469, 186)], "no", label_at=(492, 172))
    s.box(324, 188, 290, 78, "Validation far above training?", ["it fits old orders and", "fails on new ones"], "blue")
    s.arrow([(614, 227), (682, 227)], "yes")
    s.box(684, 188, 272, 78, "High variance (overfitting)", ["more data, fewer features,", "larger lambda, simpler model"], "rose")
    s.arrow([(469, 266), (469, 300)], "no", label_at=(492, 290))
    s.box(324, 302, 290, 44, "Good enough: stop here", [], "green", center=True)
    s.note(24, 188, 250, 110, "Why the order matters", ["More data cannot cure high bias.", "A bigger model cannot cure", "high variance.", "Check which one you have first."])
    return s.render(), "Two gaps tell you what is wrong: baseline to training (bias) and training to validation (variance).", "Bias and variance diagnosis flow"


def tree():
    s = Svg(W, 330, "A decision tree asks the question that un-mixes the most", "Ten orders, five late. Asking whether it is raining gives two groups of five with four late and one late. Information gain is 0.28.")
    s.box(360, 58, 260, 84, "Is it raining?", ["10 orders: 5 late, 5 on time", "entropy 1.00 (fully mixed)"], "blue", center=True)
    s.arrow([(490, 142), (250, 196)], "yes", label_at=(370, 165), curve="v"); s.arrow([(490, 142), (730, 196)], "no", label_at=(610, 165), curve="v")
    s.box(120, 198, 260, 84, "Rain group", ["5 orders: 4 late, 1 on time", "entropy 0.72 (mostly late)"], "rose", center=True)
    s.box(600, 198, 260, 84, "No-rain group", ["5 orders: 1 late, 4 on time", "entropy 0.72 (mostly on time)"], "green", center=True)
    s.text(490, 226, "Information gain", size=13, weight=700, fill=INK, anchor="middle")
    s.text(490, 246, "1.00 - 0.72 = 0.28", size=13, fill=SOFT, anchor="middle")
    s.text(490, 310, "The tree repeats this inside each group until groups are pure or a limit is reached.", size=13, fill=MUTED, anchor="middle")
    return s.render(), "A split is good when the groups underneath are less mixed than the group above.", "Decision tree split with entropy"


def ensembles():
    s = Svg(W, 340, "Two ways to combine many trees", "Bagging trains trees side by side on random samples and lets them vote. Boosting trains trees one after another, each fixing the mistakes of the ones before.")
    s.group(24, 54, 452, 268, "Bagging and random forests: trees side by side")
    s.box(180, 82, 140, 44, "Training data", [], "slate", center=True)
    for k, x in enumerate([44, 190, 336]):
        s.arrow([(250, 126), (x + 60, 152)], curve="v")
        s.box(x, 154, 120, 62, f"Tree {k + 1}", ["random sample"], "teal", center=True)
        s.arrow([(x + 60, 216), (250, 262)], curve="v")
    s.box(160, 264, 180, 44, "Vote or average", [], "blue", center=True)
    s.group(500, 54, 456, 268, "Boosting: trees one after another")
    s.box(520, 100, 124, 78, "Tree 1", ["first", "attempt"], "sand", center=True)
    s.arrow([(644, 139), (668, 139)])
    s.box(670, 100, 124, 78, "Tree 2", ["fixes tree 1's", "mistakes"], "sand", center=True)
    s.arrow([(794, 139), (818, 139)])
    s.box(820, 100, 124, 78, "Tree 3", ["fixes what", "is left"], "sand", center=True)
    for x in (582, 732, 882):
        s.arrow([(x, 178), (732, 262)], curve="v")
    s.box(630, 264, 204, 44, "Add the corrections up", [], "blue", center=True)
    return s.render(), "Bagging mainly cuts variance (jumpiness). Boosting mainly cuts bias (systematic misses).", "Bagging versus boosting"


def network():
    s = Svg(W, 330, "A neural network: layers of simple units", "Three input features feed a hidden layer of four units, then a hidden layer of three units, then one output unit that gives a probability.")
    layers = [(170, [110, 180, 250], "blue"), (400, [84, 148, 212, 276], "teal"), (610, [116, 180, 244], "teal"), (810, [180], "rose")]
    for (x1, ys1, _), (x2, ys2, _) in zip(layers, layers[1:]):
        for a in ys1:
            for b in ys2:
                s.line(x1 + 17, a, x2 - 17, b, stroke="#565656", sw=0.6)
    for x, ys, kind in layers:
        fill, stroke = KINDS[kind]
        for y in ys:
            s.add(f'<circle cx="{x}" cy="{y}" r="17" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
    for y, name in zip(layers[0][1], ["distance", "prep time", "rain"]):
        s.text(140, y + 4, name, size=13, fill=SOFT, anchor="end")
    s.text(170, 304, "Inputs", size=13, weight=700, fill=INK, anchor="middle")
    s.text(505, 304, "Hidden layers: each unit = weighted sum, then ReLU", size=13, weight=700, fill=INK, anchor="middle")
    s.text(810, 304, "Output", size=13, weight=700, fill=INK, anchor="middle")
    s.text(840, 176, "sigmoid", size=13, fill=SOFT); s.text(840, 194, "P(late)", size=13, fill=SOFT)
    s.text(505, 62, "early layers find simple patterns; later layers combine them", size=12, fill=MUTED, anchor="middle")
    return s.render(), "Every line is a weight. Training adjusts all of them at once with gradient descent and backpropagation.", "Neural network layers"


def kmeans():
    s = Svg(W, 306, "K-means repeats two moves until nothing changes", "Place K centres, assign each point to its nearest centre, move each centre to the average of its points, and repeat until no point changes group.")
    s.box(24, 76, 196, 92, "Place K centres", ["start at random points", "(the kiosks)"], "slate")
    s.arrow([(220, 122), (268, 122)], badge=1)
    s.box(270, 76, 210, 92, "Assign", ["each customer joins", "the nearest centre"], "blue")
    s.arrow([(480, 122), (528, 122)], badge=2)
    s.box(530, 76, 210, 92, "Move", ["each centre goes to the", "average of its group"], "teal")
    s.arrow([(740, 122), (788, 122)], badge=3)
    s.box(790, 76, 166, 92, "Anyone switch?", ["compare with the", "previous round"], "sand")
    s.arrow([(873, 168), (873, 226), (375, 226), (375, 170)], "yes: go round again", label_at=(624, 220))
    s.arrow([(873, 168), (873, 258)], head=False)
    s.box(790, 244, 166, 44, "no: finished", [], "green", center=True)
    s.text(24, 232, "Worked example in the text:", size=13, fill=MUTED)
    s.text(24, 252, "1, 2, 3, 10, 11, 12 with centres starting at 1 and 4", size=13, fill=MUTED)
    s.text(24, 272, "settle at 2 and 11 after two rounds.", size=13, fill=MUTED)
    return s.render(), "Each round can only lower the average distance to the centres, so the loop always ends.", "K-means loop"


def bell():
    s = Svg(W, 320, "Anomaly detection: how ordinary is this value?", "A bell curve of normal order values centred on 30 dollars with standard deviation 5. Values in the far tails have very low density and are flagged. A 500 dollar order sits four standard deviations out.")
    ox, oy, sx, sy = 420, 262, 1.62, 22000                      # x in dollars around 300
    X = lambda v: ox + sx * (v - 300)
    pdf = lambda v: math.exp(-((v - 300) ** 2) / 5000) / (50 * math.sqrt(2 * math.pi))
    Y = lambda v: oy - sy * pdf(v)
    for lo, hi in ((100, 150), (450, 520)):
        s.rect(X(lo), oy - 22, X(hi) - X(lo), 22, "#3c2931", "#c44569", sw=1)
    s.line(X(90), oy, X(530), oy, stroke=MUTED)
    s.path([(X(v), Y(v)) for v in range(100, 521, 2)], AQUA_L, 1.8)
    for v in (150, 200, 250, 300, 350, 400, 450, 500):
        s.text(X(v), oy + 18, str(v // 10), size=12, fill=MUTED, anchor="middle")
    s.text(X(520), oy + 38, "order value ($)", size=12, fill=MUTED, anchor="end")
    s.text(X(300), Y(300) - 10, "typical orders", size=13, weight=700, fill=INK, anchor="middle")
    s.text(X(125), oy - 30, "flag zone", size=12, weight=700, fill=INK, anchor="middle")
    s.text(X(462), oy - 30, "flag zone", size=12, weight=700, fill=INK, anchor="middle")
    s.dot(X(500), oy, 5.5, fill=SAND)
    s.text(X(506), oy - 30, "$50", size=12, fill=SOFT, anchor="middle")
    s.box(742, 62, 214, 126, "The rule", ["learn mean and sd from", "normal orders", "p(x) below epsilon -> flag", "epsilon tuned on validation"], "slate")
    return s.render(), "The flagged zones are where the density p(x) falls below the threshold epsilon: more than 3 standard deviations from the mean here.", "Bell curve with anomaly thresholds"


def recommender():
    s = Svg(W, 330, "Recommenders: match taste to content, then narrow down", "A user taste vector and a dish feature vector are multiplied position by position and summed to predict a rating. At scale, retrieval picks a few hundred candidates and ranking orders them.")
    s.box(24, 62, 220, 92, "Ana's taste vector", ["likes spicy: 5", "likes sweet: 0"], "blue")
    s.text(268, 114, "dot", size=13, weight=700, fill=INK, anchor="middle")
    s.box(292, 62, 220, 92, "Dish feature vector", ["how spicy: 0.9", "how sweet: 0.1"], "teal")
    s.arrow([(512, 108), (572, 108)], "add up")
    s.box(574, 62, 382, 92, "Predicted rating: 4.5 stars", ["5 x 0.9 + 0 x 0.1 = 4.5", "collaborative filtering learns both vectors from ratings"], "sand")
    s.group(24, 178, 932, 132, "Serving millions of items in two steps")
    s.box(44, 208, 200, 84, "Whole menu", ["millions of items"], "slate")
    s.arrow([(244, 250), (300, 250)], badge=1)
    s.box(302, 208, 200, 84, "Retrieval", ["fast and generous", "similar items, local favourites"], "teal")
    s.arrow([(502, 250), (558, 250)], "~300")
    s.box(560, 208, 180, 84, "Ranking", ["slow and accurate", "score each candidate"], "blue")
    s.arrow([(740, 250), (790, 250)], badge=2)
    s.box(792, 208, 146, 84, "Shown", ["the top few"], "green")
    return s.render(), "The prediction is a dot product again. Retrieval keeps the expensive ranking model away from most of the catalogue.", "Recommender rating and retrieval-ranking"


def rl():
    s = Svg(W, 356, "Reinforcement learning: act, get a score, improve", "An agent takes an action in an environment, which returns a new state and a reward. Below, a street of five stops with rewards 45 at the left end and 50 at the right end, and the best direction from each stop.")
    s.box(180, 62, 220, 84, "Agent", ["the rider app", "follows a policy"], "blue", center=True)
    s.box(580, 62, 220, 84, "Environment", ["the streets, the traffic,", "the customers"], "teal", center=True)
    s.arrow([(400, 86), (578, 86)], "action: go left or right", 1, label_at=(489, 84))
    s.arrow([(580, 126), (402, 126)], "new state and reward", 2, label_at=(489, 154))
    x0, y0, cw = 90, 228, 160
    labels = [("Stop 1", "45 points, trip ends", "sand"), ("Stop 2", "best: go left", "slate"), ("Stop 3", "best: go right", "slate"),
              ("Stop 4", "best: go right", "slate"), ("Stop 5", "50 points, trip ends", "sand")]
    for k, (name, sub, kind) in enumerate(labels):
        s.box(x0 + k * cw, y0, cw - 12, 64, name, [sub], kind, center=True)
    s.arrow([(x0 + cw + 20, y0 + 84), (x0 + 60, y0 + 84)])
    s.arrow([(x0 + 2 * cw + 20, y0 + 84), (x0 + 4 * cw + 110, y0 + 84)])
    s.text(x0 + cw + 28, y0 + 104, "Q = 40.5 left, 36.45 right", size=12, fill=MUTED)
    s.text(x0 + 3 * cw, y0 + 104, "discount 0.9 per move makes the far prize worth less", size=12, fill=MUTED)
    s.text(24, 208, "Worked example: a street of five stops", size=13, weight=700, fill=INK)
    return s.render(), "The policy is the row of arrows: one best action per state. Q-values are how it is found.", "Reinforcement learning loop and street example"


def lifecycle():
    s = Svg(W, 250, "The life of a machine learning project", "Scope the project, collect data, train and diagnose, deploy, then monitor. Monitoring feeds back into data collection and retraining.")
    names = [("Scope", ["what decision will", "the prediction change?"], "slate"), ("Data", ["collect, label,", "split"], "teal"),
             ("Train", ["fit, diagnose,", "error analysis"], "blue"), ("Deploy", ["serve predictions", "to the app"], "sand"),
             ("Monitor", ["drift, failures,", "fairness"], "rose")]
    for k, (name, lines, kind) in enumerate(names):
        x = 24 + k * 190
        s.box(x, 66, 166, 88, name, lines, kind)
        if k < 4:
            s.arrow([(x + 166, 110), (x + 188, 110)])
    s.arrow([(867, 154), (867, 204), (297, 204), (297, 156)], "new data, new mistakes: go round again", label_at=(678, 198))
    s.arrow([(487, 204), (487, 156)])
    return s.render(), "Most of the work after launch is in the loop at the bottom. The engineering around it is called MLOps.", "Machine learning project lifecycle"



def prvenn():
    s = Svg(W, 330, "Precision and recall are two views of one overlap", "A Venn diagram of 100 orders. One circle holds the 10 orders that were really late, the other the 8 the model flagged. They share 6. Four late orders were missed, two flags were false alarms, and 88 orders are outside both.")
    s.rect(40, 58, 560, 254, "none", "#5d6670", sw=0.8)
    s.text(54, 78, "100 orders", size=11.5, weight=600, fill=MUTED)
    s.circle(265, 190, 92, KINDS["blue"][1], "#338ced")
    s.circle(385, 190, 92, SAND, SAND, op=0.16)
    s.text(215, 90, "Really late: 10", size=13, weight=600, fill=INK, anchor="middle")
    s.text(440, 90, "Flagged late: 8", size=13, weight=600, fill=INK, anchor="middle")
    for x, n, lab in ((218, "4", "missed"), (325, "6", "caught"), (432, "2", "false alarms")):
        s.text(x, 190, n, size=24, weight=600, fill=INK, anchor="middle")
        s.text(x, 210, lab, size=11, fill=SOFT, anchor="middle")
    s.text(110, 280, "88", size=24, weight=600, fill=INK, anchor="middle")
    s.text(110, 298, "neither (TN)", size=11, fill=SOFT, anchor="middle")
    for x, t in ((218, "FN"), (325, "TP"), (432, "FP")):
        s.text(x, 226, t, size=11, fill=MUTED, anchor="middle")
    s.box(630, 58, 326, 84, "Precision = 6 / 8 = 0.75", ["overlap ÷ the flagged circle", "\"when it raises the alarm, is it right?\""], "sand")
    s.box(630, 152, 326, 84, "Recall = 6 / 10 = 0.60", ["overlap ÷ the really-late circle", "\"of the late orders, how many caught?\""], "blue")
    s.box(630, 246, 326, 66, "Flag more orders", ["recall can only rise; precision usually falls"], "slate")
    return s.render(), "Both metrics have the same top line, the overlap. They differ only in which circle they divide by.", "Precision and recall as a Venn diagram"


def darts():
    s = Svg(W, 310, "Bias and variance as shots at a target", "Four targets. Tight on the centre: a good model. Scattered around the centre: high variance, overfitting. Tight but off-centre: high bias, underfitting. Scattered and off-centre: both.")
    tight = [(-6, -4), (5, -7), (7, 5), (-4, 7), (0, 0), (-8, 2), (3, 9)]
    wide = [(-38, -20), (30, -42), (44, 18), (-22, 40), (4, -6), (-50, 8), (16, 50)]
    sets = [("Just right", "low bias, low variance", tight, (0, 0), 1, "good on training and on new orders"),
            ("Overfitting", "low bias, high variance", wide, (0, 0), 1, "changes a lot with the training sample"),
            ("Underfitting", "high bias, low variance", tight, (34, -30), 1, "too simple: consistently off"),
            ("Both", "high bias, high variance", wide, (26, -22), 0.55, "wrong model and too little data")]
    for k, (title, sub, pts, (ox, oy), sc, note) in enumerate(sets):
        cx, cy = 134 + k * 237, 150
        for r in (78, 52, 26):
            s.circle(cx, cy, r, "#5d6670", sw=0.8)
        s.add(f'<circle cx="{cx}" cy="{cy}" r="4" fill="{SAND}"/>')
        for dx, dy in pts:
            s.add(f'<circle cx="{cx + ox + dx * sc}" cy="{cy + oy + dy * sc}" r="4.2" fill="#338ced" stroke="#262626" stroke-width="1.5"/>')
        s.text(cx, 254, title, size=13.5, weight=600, fill=INK, anchor="middle")
        s.text(cx, 273, sub, size=12, fill=SOFT, anchor="middle")
        s.text(cx, 291, note, size=11.5, fill=MUTED, anchor="middle")
    return s.render(), "The centre is the truth. Each dot is the same model trained on a different sample of data.", "Bias and variance targets"


FIGURES = {f.__name__: f for f in [kinds, dataprep, training_loop, bowl, sigmoid, confusion, diagnose, tree,
                                    ensembles, network, kmeans, bell, recommender, rl, lifecycle, prvenn, darts]}
