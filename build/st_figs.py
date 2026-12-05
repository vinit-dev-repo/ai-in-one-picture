"""Concept diagrams for the Statistics sheet."""
from svgkit import Svg, INK, SOFT, MUTED, RULE, SAND, ROSE, TEAL, KINDS

W = 980
BLUE_L, ORANGE_L, AQUA_L = "#338ced", "#e76624", "#00a888"


def boxplot():
    s = Svg(W, 262, "A box plot is five numbers and the strays", "A horizontal box plot with its parts labelled: smallest value, lower fourth, median, upper fourth, largest value inside the fences, and one outlier drawn as a separate dot.")
    y = 150
    xs = {"min": 150, "q1": 300, "med": 400, "q3": 560, "max": 680, "out": 860}
    s.line(xs["min"], y, xs["q1"], y, stroke=SOFT, sw=1.1)
    s.line(xs["q3"], y, xs["max"], y, stroke=SOFT, sw=1.1)
    for k in ("min", "max"):
        s.line(xs[k], y - 14, xs[k], y + 14, stroke=SOFT, sw=1.1)
    s.rect(xs["q1"], y - 30, xs["q3"] - xs["q1"], 60, KINDS["blue"][0], KINDS["blue"][1])
    s.line(xs["med"], y - 30, xs["med"], y + 30, stroke=SAND, sw=1.6)
    s.dot(xs["out"], y, 5, fill=ROSE)
    labels = [("min", "smallest", "497"), ("q1", "lower fourth", "499"), ("med", "median", "500"),
              ("q3", "upper fourth", "502.5"), ("max", "largest inside", "503"), ("out", "outlier", "535")]
    for key, name, val in labels:
        s.text(xs[key], y - 46, name, size=12.5, weight=600, fill=INK, anchor="middle")
        s.text(xs[key], y + 54, val + " g", size=12.5, fill=SOFT, anchor="middle")
    s.line(xs["q1"], y + 78, xs["q3"], y + 78, stroke=MUTED, sw=0.8)
    s.line(xs["q1"], y + 73, xs["q1"], y + 83, stroke=MUTED, sw=0.8)
    s.line(xs["q3"], y + 73, xs["q3"], y + 83, stroke=MUTED, sw=0.8)
    s.text((xs["q1"] + xs["q3"]) / 2, y + 98, "fourth spread = 3.5 g: the middle half of the boxes", size=12.5, fill=MUTED, anchor="middle")
    s.text(24, 70, "Kiran's seven boxes (positions not to scale)", size=12, fill=MUTED)
    return s.render(), "The box holds the middle half of the data. A value more than 1.5 fourth spreads beyond the box is shown on its own.", "Anatomy of a box plot"


def families():
    s = Svg(W, 300, "Four counting families grow from one yes-or-no trial", "A Bernoulli trial at the top feeds four distribution families: binomial, geometric, negative binomial and Poisson, each with what is fixed and what is random.")
    s.box(370, 58, 240, 52, "One trial: success or failure", [], "slate", center=True)
    cols = [("Binomial", ["fixed: number of tries", "random: successes", "defectives in 10 boxes"], "blue"),
            ("Geometric", ["fixed: one success", "random: tries needed", "first defective box"], "teal"),
            ("Negative binomial", ["fixed: r successes", "random: failures first", "good boxes before 3 bad"], "violet"),
            ("Poisson", ["fixed: a stretch of time", "random: events in it", "customers in 10 minutes"], "sand")]
    for k, (name, lines, kind) in enumerate(cols):
        x = 24 + k * 238
        s.arrow([(490, 110), (x + 109, 156)], curve="v")
        s.box(x, 158, 218, 112, name, lines, kind)
    return s.render(), "Ask what is fixed and what is left to chance. The answer names the family.", "Discrete distribution families"


def sampling():
    s = Svg(W, 286, "From one sample to a sampling distribution", "A population with unknown mean and spread yields a sample of n boxes. A statistic such as the mean is computed. Repeating this many times gives the sampling distribution of the mean, centred on the true mean with spread sigma over root n.")
    s.box(24, 70, 200, 112, "Population", ["every box ever packed", "mean μ, spread σ", "both unknown"], "slate")
    s.box(274, 70, 200, 112, "Sample", ["n boxes you weigh", "x₁, x₂, …, xₙ", "independent draws"], "blue")
    s.box(524, 70, 180, 112, "Statistic", ["one number", "from the sample", "the mean x̄"], "teal")
    s.box(754, 70, 202, 112, "Sampling distribution", ["x̄ over all samples", "centre μ", "spread σ / √n"], "sand")
    s.arrow([(224, 126), (274, 126)], badge=1)
    s.arrow([(474, 126), (524, 126)], badge=2)
    s.arrow([(704, 126), (754, 126)], badge=3)
    for n, t, x in ((1, "draw at random", 24), (2, "compute", 344), (3, "imagine repeating steps 1 and 2 many times", 524)):
        s.badge(x + 10, 224, n)
        s.text(x + 28, 228.5, t, size=12.5, fill=SOFT)
    s.text(24, 262, "You only ever do steps 1 and 2 once. Theory (or simulation) tells you what step 3 would show.", size=12.5, fill=MUTED)
    return s.render(), "The sampling distribution is how much your statistic would wobble if the study were repeated. Its spread is the standard error.", "Population, sample, statistic, sampling distribution"


def coverage():
    s = Svg(W, 330, "Twenty studies, twenty 95% intervals, one true mean", "Twenty horizontal intervals stacked around a vertical line marking the true mean. Nineteen cross the line. One, drawn in a different colour, misses it.")
    cx, unit = 420, 45
    offs = [0.3, -1.1, 0.8, -0.2, 1.5, -0.7, 0.1, 2.3, -1.4, 0.6, -0.3, 1.0, -0.9, 0.4, -1.7, 0.2, 1.2, -0.5, 0.9, -0.1]
    half = 1.96 * unit
    s.line(cx, 62, cx, 300, stroke=SAND, sw=1.2)
    s.text(cx, 318, "true mean μ (fixed, unknown)", size=12.5, fill=SAND, anchor="middle")
    for i, o in enumerate(offs):
        y = 74 + i * 11.4
        c = cx + o * unit
        miss = abs(o) > 1.96
        col = ROSE if miss else BLUE_L
        s.line(c - half, y, c + half, y, stroke=col, sw=1.3)
        s.add(f'<circle cx="{c:.1f}" cy="{y:.1f}" r="2.4" fill="{col}"/>')
    s.box(700, 70, 256, 94, "19 of 20 cover μ", ["each interval is centred on", "its own sample mean"], "blue")
    s.box(700, 180, 256, 94, "1 of 20 misses", ["an unlucky sample; you", "cannot tell which one it is"], "rose")
    s.text(24, 70, "study 1", size=11.5, fill=MUTED)
    s.text(24, 294, "study 20", size=11.5, fill=MUTED)
    return s.render(), "The 95% belongs to the recipe: across many studies, 95% of the intervals it produces cover the true value.", "What a confidence level means"


def errors():
    s = Svg(W, 318, "Two ways a test can be wrong", "A two by two table. Rejecting a true null hypothesis is a type one error, a false alarm, with chance alpha. Failing to reject a false null is a type two error, a miss, with chance beta. The other two cells are correct decisions.")
    s.box(240, 58, 350, 44, "In truth, H₀ is true (machine is fine)", [], "slate", center=True)
    s.box(606, 58, 350, 44, "In truth, H₀ is false (machine is off)", [], "slate", center=True)
    s.box(24, 112, 200, 90, "You reject H₀", ["\"the machine is off\""], "slate")
    s.box(24, 212, 200, 90, "You fail to reject H₀", ["\"no evidence it is off\""], "slate")
    s.box(240, 112, 350, 90, "Type I error: a false alarm", ["chance = α, the significance level", "you choose it in advance (often 0.05)"], "rose")
    s.box(606, 112, 350, 90, "Correct: the drift is caught", ["chance = 1 − β, the power", "grows with sample size and effect size"], "green")
    s.box(240, 212, 350, 90, "Correct: no false alarm", ["chance = 1 − α"], "green")
    s.box(606, 212, 350, 90, "Type II error: a miss", ["chance = β", "shrinking α makes β grow, unless n grows"], "sand")
    return s.render(), "A type I error is a false alarm and a type II error is a missed effect. For a fixed sample size, lowering one raises the other.", "Type I and type II errors"


def whichtest():
    s = Svg(W, 372, "Choosing a test: what is being compared, and how were the groups formed?", "Three columns. Means: paired t-test for the same units measured twice, Welch t-test for two separate groups, ANOVA for three or more. Proportions: one-proportion z-test or two-proportion z-test. Counts in categories: chi-square goodness of fit or chi-square independence.")
    cols = [("Means of a measurement", "blue",
             [("Same units, measured twice", "paired t-test"), ("Two separate groups", "two-sample (Welch) t-test"), ("Three or more groups", "one-way ANOVA")]),
            ("Proportions (yes / no)", "teal",
             [("One group against a stated value", "one-proportion z-test"), ("Two groups: an A/B test", "two-proportion z-test")]),
            ("Counts in categories", "sand",
             [("One factor against stated shares", "chi-square goodness of fit"), ("Two factors in one table", "chi-square test of independence")])]
    for k, (head, kind, rows) in enumerate(cols):
        x = 24 + k * 322
        s.box(x, 58, 288, 46, head, [], "slate", center=True)
        s.arrow([(x + 144, 104), (x + 144, 130)])
        for j, (when, test) in enumerate(rows):
            s.box(x, 132 + j * 78, 288, 66, when, [test], kind)
    return s.render(), "Settle two things first: the kind of number (a mean, a proportion, counts) and whether the groups are paired or separate.", "A chooser for common tests"


def regression():
    s = Svg(W, 330, "What least squares splits apart", "Five points with a fitted line and vertical residual sticks. The total variation of y, ten, splits into eight point one explained by the line and one point nine left over, giving R squared of zero point eight one.")
    X = lambda v: 70 + v * 68
    Y = lambda v: 292 - v * 32
    s.line(X(0), Y(0), X(6), Y(0), stroke=MUTED, sw=0.8)
    s.line(X(0), Y(0), X(0), Y(7), stroke=MUTED, sw=0.8)
    s.line(X(0), Y(4), X(6), Y(4), stroke=RULE, sw=0.9)
    s.text(X(0) + 8, Y(4) - 6, "mean of y = 4", size=11.5, fill=MUTED)
    pts = [(1, 2), (2, 3), (3, 5), (4, 4), (5, 6)]
    b0, b1 = 1.3, 0.9
    for x, y in pts:
        s.line(X(x), Y(y), X(x), Y(b0 + b1 * x), stroke=ORANGE_L, sw=1.4)
    s.path([(X(0.3), Y(b0 + b1 * 0.3)), (X(5.8), Y(b0 + b1 * 5.8))], BLUE_L, 1.6)
    for x, y in pts:
        s.dot(X(x), Y(y), 4.2, fill=INK)
    s.text(X(5.8) - 150, Y(b0 + b1 * 5.8) - 16, "ŷ = 1.3 + 0.9 x", size=12.5, weight=600, fill=INK)
    s.text(X(4) + 8, Y(4.4), "residual", size=11.5, fill=ORANGE_L)
    s.text(X(6), Y(0) + 18, "leaflets (hundreds)", size=11, fill=MUTED, anchor="end")
    s.text(X(0) - 4, Y(7) - 6, "boxes sold (hundreds)", size=11, fill=MUTED)
    s.box(560, 62, 396, 62, "Total variation of y:  Syy = 10", ["squared distances from the mean of y"], "slate")
    s.arrow([(660, 124), (660, 148)])
    s.arrow([(860, 124), (860, 148)])
    s.box(560, 150, 190, 84, "Explained", ["SSR = 8.1", "the line's share"], "blue")
    s.box(766, 150, 190, 84, "Left over", ["SSE = 1.9", "the orange sticks"], "orange")
    s.box(560, 250, 396, 52, "R² = 8.1 / 10 = 0.81", [], "sand", center=True)
    return s.render(), "The line is chosen to make the orange sticks, squared and added, as small as possible. R-squared is the share of the variation it accounts for.", "Regression: explained and leftover variation"


FIGURES = {f.__name__: f for f in [boxplot, families, sampling, coverage, errors, whichtest, regression]}
