"""Concept diagrams for the Deep Learning sheet."""
from svgkit import Svg, INK, SOFT, MUTED, RULE, SAND, ROSE, KINDS

W = 980


def _unit(s, x, y, kind, r=17, label=None):
    fill, stroke = KINDS[kind]
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
    if label:
        s.text(x, y + 4, label, size=11.5, weight=600, fill=INK, anchor="middle")


def neuron():
    s = Svg(W, 262, "One neuron: weigh, add, squash", "Two inputs are multiplied by their weights, added together with a bias, and passed through an activation function to give one output.")
    s.box(24, 70, 150, 50, "input 1 = 1", [], "slate", center=True)
    s.box(24, 150, 150, 50, "input 2 = 0", [], "slate", center=True)
    s.arrow([(174, 95), (318, 122)], "weight 2", label_at=(246, 88), curve="h")
    s.arrow([(174, 175), (318, 148)], "weight 2", label_at=(246, 196), curve="h")
    s.box(320, 96, 210, 78, "Add them up", ["2x1 + 2x0 + bias (-1)", "total z = 1"], "blue")
    s.arrow([(530, 135), (588, 135)], badge=1)
    s.box(590, 96, 180, 78, "Squash", ["activation g(z)", "sigmoid(1) = 0.73"], "teal")
    s.arrow([(770, 135), (828, 135)], badge=2)
    s.box(830, 96, 126, 78, "Output", ["a = 0.73"], "sand")
    s.text(24, 240, "The weights say how much each input matters. The bias shifts how easily the neuron fires.", size=13, fill=MUTED)
    return s.render(), "A network is many of these, arranged in layers, with every weight learned from examples.", "A single neuron"


def xor():
    s = Svg(W, 300, "Three neurons solve what one cannot", "Inputs A and B feed two hidden ReLU neurons. The first counts the marks, the second detects both present. The output subtracts twice the second from the first, giving exclusive or.")
    xa, xh, xo = 150, 470, 790
    for y, kind in ((110, "slate"), (210, "slate")):
        pass
    for ya in (110, 210):
        for yh in (100, 220):
            s.line(xa + 17, ya, xh - 17, yh, stroke="#565656", sw=0.7)
    for yh in (100, 220):
        s.line(xh + 17, yh, xo - 17, 160, stroke="#565656", sw=0.7)
    _unit(s, xa, 110, "slate", label="A"); _unit(s, xa, 210, "slate", label="B")
    _unit(s, xh, 100, "teal", label="h1"); _unit(s, xh, 220, "teal", label="h2")
    _unit(s, xo, 160, "rose", label="out")
    s.text(xh + 28, 96, "ReLU(A + B)", size=12.5, weight=600, fill=INK); s.text(xh + 28, 114, "how many marks?", size=12, fill=MUTED)
    s.text(xh + 28, 216, "ReLU(A + B - 1)", size=12.5, weight=600, fill=INK); s.text(xh + 28, 234, "are both present?", size=12, fill=MUTED)
    s.text(xo + 28, 156, "h1 - 2 x h2", size=12.5, weight=600, fill=INK); s.text(xo + 28, 174, "exactly one mark", size=12, fill=MUTED)
    s.text(xa, 268, "Inputs", size=12.5, weight=600, fill=INK, anchor="middle")
    s.text(xh, 268, "Hidden layer", size=12.5, weight=600, fill=INK, anchor="middle")
    s.text(xo, 268, "Output", size=12.5, weight=600, fill=INK, anchor="middle")
    s.text(24, 70, "all four weights into the hidden layer are 1", size=12, fill=MUTED)
    return s.render(), "The hidden layer invents two new features. In those features, the answer is a simple weighted sum.", "XOR network"


def backprop():
    s = Svg(W, 300, "Forward to predict, backward to assign blame", "Top row, left to right: input, layer one, layer two, loss. Bottom row, right to left: the gradient of the loss is passed back through layer two and layer one, producing an update for each layer's weights.")
    s.text(24, 70, "FORWARD: compute and remember", size=11.5, weight=700, fill=MUTED)
    s.box(24, 82, 150, 62, "Inputs X", ["pixels"], "slate")
    s.arrow([(174, 113), (218, 113)])
    s.box(220, 82, 200, 62, "Layer 1", ["Z1 = X W1 + b1, A1 = ReLU"], "blue")
    s.arrow([(420, 113), (464, 113)])
    s.box(466, 82, 200, 62, "Layer 2", ["scores, then softmax P"], "blue")
    s.arrow([(666, 113), (710, 113)])
    s.box(712, 82, 244, 62, "Loss", ["cross-entropy against truth Y"], "rose")
    s.arrow([(834, 144), (834, 208)], "start here", label_at=(876, 180))
    s.text(24, 196, "BACKWARD: multiply slopes along the chain", size=11.5, weight=700, fill=MUTED)
    s.box(712, 210, 244, 62, "dZ2 = (P - Y) / m", ["prediction minus truth"], "sand")
    s.arrow([(712, 241), (668, 241)], badge=1)
    s.box(466, 210, 200, 62, "Blame for layer 2", ["dW2 = A1' dZ2"], "sand")
    s.arrow([(466, 241), (422, 241)], badge=2)
    s.box(220, 210, 200, 62, "Blame for layer 1", ["dZ1 = (dZ2 W2') x ReLU slope"], "sand")
    s.arrow([(220, 241), (176, 241)], badge=3)
    s.box(24, 210, 150, 62, "Update", ["W = W - lr x dW"], "green")
    return s.render(), "Backpropagation reuses the values saved on the way forward, which is why one backward pass costs about the same as one forward pass.", "Forward and backward passes"


def minibatch():
    s = Svg(W, 270, "One epoch of mini-batch training", "Shuffle the training set, cut it into mini-batches, and for each batch run forward, loss, backward and an optimiser step. After the last batch, check the dev set and start the next epoch.")
    s.box(24, 78, 150, 84, "Shuffle", ["the whole", "training set"], "slate")
    s.arrow([(174, 120), (212, 120)], badge=1)
    s.box(214, 78, 150, 84, "Take a batch", ["the next 64", "examples"], "slate")
    s.arrow([(364, 120), (402, 120)], badge=2)
    s.box(404, 78, 150, 84, "Forward", ["predictions", "and loss"], "blue")
    s.arrow([(554, 120), (592, 120)], badge=3)
    s.box(594, 78, 150, 84, "Backward", ["a gradient for", "every weight"], "sand")
    s.arrow([(744, 120), (782, 120)], badge=4)
    s.box(784, 78, 172, 84, "Optimiser step", ["Adam nudges", "every weight"], "teal")
    s.arrow([(870, 162), (870, 212), (289, 212), (289, 164)], "batches left: take the next one", label_at=(580, 206))
    s.text(24, 250, "When the batches run out, the epoch is over: measure the dev set, then shuffle and go again.", size=13, fill=MUTED)
    return s.render(), "Many cheap, slightly noisy steps beat one expensive exact step.", "Mini-batch training loop"


def dropout():
    s = Svg(W, 300, "Dropout: a different thinned network at every step", "Left: the full network. Right: the same network during one training step, with some hidden units switched off and their connections removed.")
    def net(x0, dropped, title, sub):
        s.text(x0 + 190, 74, title, size=13.5, weight=600, fill=INK, anchor="middle")
        s.text(x0 + 190, 92, sub, size=12, fill=MUTED, anchor="middle")
        layers = [(x0 + 50, [140, 200, 260]), (x0 + 190, [116, 164, 212, 260]), (x0 + 330, [170, 230])]
        alive = lambda li, k: not (li == 1 and k in dropped)
        for li in range(2):
            for i, a in enumerate(layers[li][1]):
                for j, b in enumerate(layers[li + 1][1]):
                    if alive(li, i) and alive(li + 1, j):
                        s.line(layers[li][0] + 15, a, layers[li + 1][0] - 15, b, stroke="#5a5a5a", sw=0.7)
        for li, (x, ys) in enumerate(layers):
            for k, y in enumerate(ys):
                if alive(li, k):
                    _unit(s, x, y, ["slate", "teal", "rose"][li], r=15)
                else:
                    s.add(f'<circle cx="{x}" cy="{y}" r="15" fill="none" stroke="#5a5a5a" stroke-width="1" stroke-dasharray="3 3"/>')
                    s.text(x, y + 4, "off", size=10.5, fill=MUTED, anchor="middle")
    net(60, set(), "At test time", "every unit present")
    net(520, {1, 3}, "During one training step", "two hidden units switched off at random")
    return s.render(), "No unit can depend on a particular partner, so each one has to carry useful information itself.", "Dropout"


def families():
    s = Svg(W, 262, "Four architectures, four assumptions about the data", "MLP assumes nothing. CNN assumes nearby values belong together. RNN assumes the data arrives in order. Transformer lets every element attend to every other.")
    s.box(24, 62, 222, 128, "MLP", ["everything connects", "to everything", "assumes: nothing", "good for: tables"], "slate")
    s.box(260, 62, 222, 128, "CNN", ["small filters slide", "over the input", "assumes: neighbours matter", "good for: images"], "blue")
    s.box(496, 62, 222, 128, "RNN / LSTM", ["reads one step at a time,", "carries a memory", "assumes: order matters", "good for: short sequences"], "teal")
    s.box(732, 62, 224, 128, "Transformer", ["every element looks at", "every other (attention)", "assumes: anything may relate", "good for: text, and most else"], "sand")
    s.text(24, 222, "The more an architecture's assumption matches the data, the less data it needs.", size=13, fill=MUTED)
    s.text(24, 242, "The transformer assumes the least and, given enough data, now leads in most fields.", size=13, fill=MUTED)
    return s.render(), "Choosing an architecture is choosing which structure in the data to build in instead of learn.", "Neural network architecture families"



def lrate():
    s = Svg(W, 300, "The learning rate decides the size of every step", "Three bowls. With a rate that is too small the ball creeps and stops short. With a good rate it reaches the bottom in a few steps. With a rate that is too large it jumps across the bowl and climbs out.")
    panels = [("Too small", "safe but slow: may never arrive", [-0.92, -0.80, -0.70, -0.62, -0.55], "slate"),
              ("About right", "big steps first, small ones near the bottom", [-0.92, -0.42, -0.16, -0.05, 0.0], "green"),
              ("Too large", "overshoots, and each jump lands higher", [-0.40, 0.52, -0.66, 0.80, -0.95], "rose")]
    for k, (name, words, xs, kind) in enumerate(panels):
        x0 = 24 + k * 318
        s.rect(x0, 58, 300, 224, KINDS[kind][0], KINDS[kind][1])
        s.text(x0 + 16, 82, name, size=14, weight=600, fill=INK)
        X = lambda v: x0 + 150 + v * 120
        Y = lambda v: 232 - v * v * 130
        s.path([(X(-1 + i / 20), Y(-1 + i / 20)) for i in range(41)], "#9e9e9e", 1.2)
        for a, b in zip(xs, xs[1:]):
            s.hop((X(a), Y(a) - 4), (X(b), Y(b) - 4), lift=10 if kind != "rose" else 22)
        for i, v in enumerate(xs):
            s.dot(X(v), Y(v), 4.2, fill=SAND if i == len(xs) - 1 else INK)
        s.text(x0 + 150, 268, words, size=12, fill=SOFT, anchor="middle")
    return s.render(), "The curve is the loss and the dots are successive weights. Tune the learning rate before anything else.", "Learning rate too small, right, too large"


FIGURES = {f.__name__: f for f in [neuron, xor, backprop, minibatch, dropout, families, lrate]}
