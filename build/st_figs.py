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


def _circle(s, cx, cy, r, stroke, fill=None, op=0.22, sw=1.1):
    f = f'fill="{fill}" fill-opacity="{op}"' if fill else 'fill="none"'
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" {f} stroke="{stroke}" stroke-width="{sw}"/>')


def _lens(s, cx1, cx2, cy, r, fill, op=0.55):
    xm = (cx1 + cx2) / 2
    dy = (r * r - ((cx2 - cx1) / 2) ** 2) ** 0.5
    s.add(f'<path d="M{xm} {cy - dy:.1f} A{r} {r} 0 0 1 {xm} {cy + dy:.1f} A{r} {r} 0 0 1 {xm} {cy - dy:.1f} Z" fill="{fill}" fill-opacity="{op}"/>')


def venn():
    s = Svg(W, 330, "The tray as two overlapping circles", "A Venn diagram of 20 pieces. The kaju circle holds 8, the silver-leaf circle holds 6, and 3 pieces sit in the overlap. Five are kaju only, three are leaf only, nine are neither.")
    s.rect(40, 58, 560, 254, "none", "#5d6670", sw=0.8)
    s.text(54, 78, "Tray: 20 pieces", size=11.5, weight=600, fill=MUTED)
    _circle(s, 265, 190, 92, KINDS["blue"][1], BLUE_L)
    _circle(s, 385, 190, 92, SAND, SAND, op=0.16)
    s.text(215, 90, "Kaju: 8", size=13, weight=600, fill=INK, anchor="middle")
    s.text(440, 90, "Silver leaf: 6", size=13, weight=600, fill=INK, anchor="middle")
    for x, n, lab in ((218, "5", "kaju only"), (325, "3", "both"), (432, "3", "leaf only")):
        s.text(x, 190, n, size=24, weight=600, fill=INK, anchor="middle")
        s.text(x, 210, lab, size=11.5, fill=SOFT, anchor="middle")
    s.text(86, 282, "9", size=24, weight=600, fill=INK, anchor="middle")
    s.text(86, 300, "neither", size=11.5, fill=SOFT, anchor="middle")
    s.box(630, 58, 326, 84, "Kaju or leaf", ["5 + 3 + 3 = 11 of 20 = 0.55", "same as 0.40 + 0.30 − 0.15"], "blue")
    s.box(630, 152, 326, 84, "Why subtract the overlap", ["8 + 6 = 14 counts the middle 3", "twice; take them off once"], "sand")
    s.box(630, 246, 326, 66, "Neither", ["9 of 20 = 0.45 = 1 − 0.55"], "slate")
    return s.render(), "Every probability on the tray is a count of pieces in a region, divided by 20. Add the regions up and you get all 20.", "Venn diagram of the tray"


def given():
    s = Svg(W, 312, "Conditioning shrinks the world to one circle", "Two Venn diagrams. On the left every piece on the tray counts, and leaf is 6 of 20. On the right only the kaju circle counts, and leaf is 3 of those 8.")
    for k, (head, sub) in enumerate((("Before: any of the 20 pieces", "P(leaf) = 6 / 20 = 0.30"), ("After you learn it is kaju: only these 8", "P(leaf | kaju) = 3 / 8 = 0.375"))):
        x0 = 24 + k * 478
        s.rect(x0, 58, 454, 236, "none", "#5d6670", sw=0.8)
        s.text(x0 + 16, 82, head, size=13.5, weight=600, fill=INK)
        c1, c2, cy, r = x0 + 180, x0 + 270, 178, 74
        if k == 0:
            _circle(s, c1, cy, r, KINDS["blue"][1], BLUE_L, op=0.14)
            _circle(s, c2, cy, r, SAND, SAND, op=0.3)
        else:
            _circle(s, c1, cy, r, KINDS["blue"][1], BLUE_L, op=0.3, sw=1.6)
            _lens(s, c1, c2, cy, r, SAND)
            _circle(s, c2, cy, r, "#5d6670", sw=0.8)
        dim = MUTED if k else INK
        s.text(c1 - 42, cy + 7, "5", size=20, weight=600, fill=INK, anchor="middle")
        s.text((c1 + c2) / 2, cy + 7, "3", size=20, weight=600, fill=INK, anchor="middle")
        s.text(c2 + 42, cy + 7, "3", size=20, weight=600, fill=dim, anchor="middle")
        s.text(x0 + 40, 262, "9", size=20, weight=600, fill=dim, anchor="middle")
        s.text(c1 - 60, 104, "kaju", size=12, fill=SOFT, anchor="middle")
        s.text(c2 + 60, 104, "leaf", size=12, fill=SOFT if k == 0 else MUTED, anchor="middle")
        s.text(x0 + 438, 280, sub, size=13.5, weight=600, fill=SAND, anchor="end")
    return s.render(), "P(leaf | kaju) is the overlap as a share of the kaju circle. Everything outside that circle has stopped mattering.", "Conditional probability on a Venn diagram"


def apart():
    s = Svg(W, 300, "Disjoint is not independent", "Left: two circles that do not touch, meaning the events cannot happen together. Right: a square with a vertical band covering 40 percent of the width and a horizontal band covering 30 percent of the height; they cross in a patch that is 12 percent of the square.")
    s.rect(24, 58, 454, 224, "none", "#5d6670", sw=0.8)
    s.text(40, 82, "Disjoint: they cannot happen together", size=13.5, weight=600, fill=INK)
    _circle(s, 150, 168, 58, KINDS["blue"][1], BLUE_L)
    _circle(s, 330, 168, 58, SAND, SAND, op=0.16)
    s.text(150, 173, "A", size=18, weight=600, fill=INK, anchor="middle")
    s.text(330, 173, "B", size=18, weight=600, fill=INK, anchor="middle")
    s.text(40, 250, "P(A and B) = 0. Learn that A happened and you know", size=12.5, fill=SOFT)
    s.text(40, 268, "B did not: as dependent as two events can be.", size=12.5, fill=SOFT)
    s.rect(502, 58, 454, 224, "none", "#5d6670", sw=0.8)
    s.text(518, 82, "Independent: one says nothing about the other", size=13.5, weight=600, fill=INK)
    x, y, a = 530, 100, 130
    s.rect(x, y, a, a, "none", MUTED, sw=0.8, rx=0)
    s.add(f'<rect x="{x}" y="{y}" width="{a * 0.4}" height="{a}" fill="{BLUE_L}" fill-opacity="0.3"/>')
    s.add(f'<rect x="{x}" y="{y}" width="{a}" height="{a * 0.3}" fill="{SAND}" fill-opacity="0.3"/>')
    s.text(700, 118, "A: the left 40% of the square", size=12.5, fill=SOFT)
    s.text(700, 140, "B: the top 30% of the square", size=12.5, fill=SOFT)
    s.text(700, 170, "overlap = 0.4 × 0.3 = 0.12", size=13, weight=600, fill=SAND)
    s.text(700, 192, "B fills 30% of A, and 30%", size=12.5, fill=SOFT)
    s.text(700, 210, "of everything outside A", size=12.5, fill=SOFT)
    s.text(518, 268, "P(B | A) = P(B). The events overlap, by exactly the product.", size=12.5, fill=SOFT)
    return s.render(), "Independent events must overlap (unless one is impossible). Events that cannot overlap are the opposite of independent.", "Disjoint events compared with independent events"


def cooks():
    s = Svg(W, 322, "Bayes drawn to scale: whose strip is bigger?", "A square split 60 to 40 between Asha and Bala. A thin strip along the bottom marks underweight boxes: 2 percent of Asha's part and 5 percent of Bala's. Enlarged, the strip is 12 Asha boxes and 20 Bala boxes.")
    x, y, a = 50, 78, 200
    s.add(f'<rect x="{x}" y="{y}" width="{a * 0.6}" height="{a}" fill="{KINDS["blue"][0]}" stroke="{KINDS["blue"][1]}" stroke-width="0.9"/>')
    s.add(f'<rect x="{x + a * 0.6}" y="{y}" width="{a * 0.4}" height="{a}" fill="{KINDS["teal"][0]}" stroke="{KINDS["teal"][1]}" stroke-width="0.9"/>')
    s.add(f'<rect x="{x}" y="{y + a * 0.98}" width="{a * 0.6}" height="{a * 0.02}" fill="{ROSE}"/>')
    s.add(f'<rect x="{x + a * 0.6}" y="{y + a * 0.95}" width="{a * 0.4}" height="{a * 0.05}" fill="{ROSE}"/>')
    s.text(x + 60, y + 90, "Asha", size=14, weight=600, fill=INK, anchor="middle")
    s.text(x + 60, y + 110, "60% of boxes", size=12, fill=SOFT, anchor="middle")
    s.text(x + 160, y + 90, "Bala", size=14, weight=600, fill=INK, anchor="middle")
    s.text(x + 160, y + 110, "40%", size=12, fill=SOFT, anchor="middle")
    s.text(x, y + a + 20, "rose strip = underweight: 2% of Asha's, 5% of Bala's", size=11.5, fill=MUTED)
    s.arrow([(x + a + 8, y + a - 5), (330, y + a - 5), (330, 170), (398, 170)])
    s.text(400, 122, "The underweight strip, enlarged: 32 boxes in every 1,000", size=13.5, weight=600, fill=INK)
    bx, bw = 400, 556
    s.add(f'<rect x="{bx}" y="140" width="{bw * 12 / 32}" height="60" fill="{KINDS["blue"][0]}" stroke="{ROSE}" stroke-width="1.1"/>')
    s.add(f'<rect x="{bx + bw * 12 / 32}" y="140" width="{bw * 20 / 32}" height="60" fill="{KINDS["teal"][0]}" stroke="{ROSE}" stroke-width="1.1"/>')
    s.text(bx + bw * 6 / 32, 176, "Asha: 12", size=14, weight=600, fill=INK, anchor="middle")
    s.text(bx + bw * 22 / 32, 176, "Bala: 20", size=14, weight=600, fill=INK, anchor="middle")
    s.text(400, 232, "P(Bala | underweight) = 20 / 32 = 0.625", size=14, weight=600, fill=SAND)
    s.text(400, 256, "Bala's column is narrower, but his strip is two and a half times as tall.", size=12.5, fill=SOFT)
    return s.render(), "Bayes' rule compares areas: each cook's share of the boxes times that cook's underweight rate.", "Bayes rule as areas of a square"


def _bell(s, X, base, scale, lo, hi, fill=None, op=0.3, stroke=None):
    import math
    zs = [lo + (hi - lo) * i / 80 for i in range(81)]
    pts = [(X(z), base - scale * math.exp(-z * z / 2) / math.sqrt(2 * math.pi)) for z in zs]
    if fill:
        d = f"M{X(lo):.1f} {base} " + " ".join(f"L{x:.1f} {y:.1f}" for x, y in pts) + f" L{X(hi):.1f} {base} Z"
        s.add(f'<path d="{d}" fill="{fill}" fill-opacity="{op}"/>')
    if stroke:
        s.path(pts, stroke, 1.6)


def zruler():
    s = Svg(W, 350, "One ruler for every normal curve: standard deviations from the mean", "A bell curve of box weights centred on 500 grams. Shaded bands show that 68 percent of boxes lie within one standard deviation, 95 percent within two, and 99.7 percent within three.")
    X = lambda z: 490 + z * 112
    base = 220
    for k, op in ((3, 0.12), (2, 0.2), (1, 0.34)):
        _bell(s, X, base, 380, -k, k, fill=BLUE_L, op=op)
    _bell(s, X, base, 380, -3.6, 3.6, stroke=BLUE_L)
    s.line(X(-3.7), base, X(3.7), base, stroke=MUTED, sw=0.8)
    for z in range(-3, 4):
        s.line(X(z), base, X(z), base + 6, stroke=MUTED, sw=0.8)
        s.text(X(z), base + 22, f"{500 + 4 * z} g", size=12, fill=SOFT, anchor="middle")
        s.text(X(z), base + 40, f"z = {z:+d}" if z else "z = 0", size=11.5, fill=MUTED, anchor="middle")
    for k, lab, yy in ((1, "68% of boxes", 276), (2, "95%", 298), (3, "99.7%", 320)):
        s.line(X(-k), yy, X(k), yy, stroke=SAND, sw=1)
        s.line(X(-k), yy - 4, X(-k), yy + 4, stroke=SAND, sw=1)
        s.line(X(k), yy - 4, X(k), yy + 4, stroke=SAND, sw=1)
        s.rect(X(0) - 52, yy - 9, 104, 18, "#262626", "#262626", rx=0)
        s.text(X(0), yy + 4.5, lab, size=12.5, weight=600, fill=SAND, anchor="middle")
    s.text(40, 78, "mean 500 g", size=12, fill=MUTED)
    s.text(40, 96, "standard deviation 4 g", size=12, fill=MUTED)
    return s.render(), "Standardising relabels the axis in standard deviations. After that, every normal distribution is this same picture.", "The 68-95-99.7 rule on a z ruler"


def tails():
    s = Svg(W, 330, "Where the test statistic lands decides the verdict", "A standard normal curve. The two tails beyond plus and minus 1.96 are the rejection region, 2.5 percent each. The observed z of 2.4 falls in the right-hand tail. The area beyond plus and minus 2.4 is the p-value, 0.016.")
    X = lambda z: 490 + z * 112
    base = 226
    _bell(s, X, base, 380, -3.6, 3.6, stroke=BLUE_L)
    _bell(s, X, base, 380, -3.6, -1.96, fill=ROSE, op=0.55)
    _bell(s, X, base, 380, 1.96, 3.6, fill=ROSE, op=0.55)
    _bell(s, X, base, 380, 2.4, 3.6, fill=SAND, op=0.75)
    _bell(s, X, base, 380, -3.6, -2.4, fill=SAND, op=0.75)
    s.line(X(-3.7), base, X(3.7), base, stroke=MUTED, sw=0.8)
    for z, lab in ((-1.96, "−1.96"), (0, "0"), (1.96, "+1.96")):
        s.line(X(z), base, X(z), base + 6, stroke=MUTED, sw=0.8)
        s.text(X(z), base + 22, lab, size=12, fill=SOFT, anchor="middle")
    s.line(X(2.4), base + 6, X(2.4), 118, stroke=SAND, sw=1.2)
    s.text(X(2.4), 108, "your z = 2.4", size=13, weight=600, fill=SAND, anchor="middle")
    s.text(X(0), 150, "fail to reject H₀", size=13.5, weight=600, fill=INK, anchor="middle")
    s.text(X(0), 170, "95% of samples land here", size=12, fill=SOFT, anchor="middle")
    s.text(X(0), 188, "when H₀ is true", size=12, fill=SOFT, anchor="middle")
    s.text(X(-2.75), 150, "reject H₀", size=13.5, weight=600, fill=INK, anchor="middle")
    s.text(X(-2.75), 170, "2.5% of the area", size=12, fill=SOFT, anchor="middle")
    s.text(X(3.25), 170, "reject H₀", size=13.5, weight=600, fill=INK, anchor="middle")
    s.text(X(3.25), 190, "2.5%", size=12, fill=SOFT, anchor="middle")
    s.add(f'<rect x="40" y="276" width="14" height="14" fill="{ROSE}" fill-opacity="0.55"/>')
    s.text(62, 288, "rejection region: beyond ±1.96, total area α = 0.05, fixed before seeing data", size=12.5, fill=SOFT)
    s.add(f'<rect x="40" y="300" width="14" height="14" fill="{SAND}" fill-opacity="0.75"/>')
    s.text(62, 312, "p-value: area at least as far out as your z, both tails = 0.016", size=12.5, fill=SOFT)
    return s.render(), "The rejection region is drawn before the data arrives. The p-value is the tail area measured from where your statistic actually landed.", "Rejection region and p-value on the standard normal curve"


def darts():
    s = Svg(W, 310, "Bias is where the shots centre; variance is how far they scatter", "Four targets. Shots tight on the centre: low bias, low variance. Shots spread around the centre: low bias, high variance. Shots tight but off to one side: high bias, low variance. Shots spread and off to one side: both high.")
    tight = [(-6, -4), (5, -7), (7, 5), (-4, 7), (0, 0), (-8, 2), (3, 9)]
    wide = [(-38, -20), (30, -42), (44, 18), (-22, 40), (4, -6), (-50, 8), (16, 50)]
    sets = [("On target, tight", "low bias, low variance", tight, (0, 0), "the goal"),
            ("On target, scattered", "low bias, high variance", wide, (0, 0), "an unbiased estimator, tiny sample"),
            ("Off target, tight", "high bias, low variance", tight, (34, -30), "steady but systematically wrong"),
            ("Off target, scattered", "high bias, high variance", wide, (26, -22), "wrong and unreliable")]
    for k, (title, sub, pts, (ox, oy), note) in enumerate(sets):
        cx, cy = 134 + k * 237, 150
        for r in (78, 52, 26):
            _circle(s, cx, cy, r, "#5d6670", sw=0.8)
        s.add(f'<circle cx="{cx}" cy="{cy}" r="4" fill="{SAND}"/>')
        for dx, dy in pts:
            s.add(f'<circle cx="{cx + ox + dx * (0.55 if pts is wide and ox else 1)}" cy="{cy + oy + dy * (0.55 if pts is wide and ox else 1)}" r="4.2" fill="{BLUE_L}" stroke="#262626" stroke-width="1.5"/>')
        s.text(cx, 254, title, size=13.5, weight=600, fill=INK, anchor="middle")
        s.text(cx, 273, sub, size=12, fill=SOFT, anchor="middle")
        s.text(cx, 291, note, size=11.5, fill=MUTED, anchor="middle")
    return s.render(), "The centre is the true value and each dot is the estimate from one sample. Mean squared error adds the scatter to the squared miss of the centre.", "Bias and variance as shots at a target"


FIGURES = {f.__name__: f for f in [boxplot, venn, given, cooks, apart, families, zruler, sampling, darts, coverage, tails, errors, whichtest, regression]}
