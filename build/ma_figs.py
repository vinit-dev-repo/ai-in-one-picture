"""Concept diagrams for the Maths sheet."""
import math
from svgkit import Svg, INK, SOFT, MUTED, RULE, SAND, ROSE, TEAL, KINDS

W = 980
BLUE_L, ORANGE_L, AQUA_L = "#338ced", "#e76624", "#00a888"


def _axes(s, ox, oy, w, h):
    s.line(ox, oy, ox + w, oy, stroke=MUTED, sw=0.8)
    s.line(ox, oy, ox, oy - h, stroke=MUTED, sw=0.8)


def lines():
    s = Svg(W, 300, "Two bills as two lines: three things can happen", "Three panels. Lines that cross once give one solution. The same line drawn twice gives infinitely many. Parallel lines give none.")
    panels = [("One crossing: one answer", "non-singular", [(2, 1, 50), (1, 1, 30)], "green"),
              ("Same line twice: endless answers", "singular, redundant", [(2, 1, 50), (4, 2, 100)], "sand"),
              ("Parallel lines: no answer", "singular, contradictory", [(2, 1, 50), (4, 2, 90)], "rose")]
    for k, (title, sub, eqs, kind) in enumerate(panels):
        x0 = 24 + k * 318
        s.rect(x0, 58, 300, 224, KINDS[kind][0], KINDS[kind][1])
        s.text(x0 + 14, 82, title, size=13.5, weight=600, fill=INK)
        s.text(x0 + 14, 100, sub, size=12, fill=MUTED)
        ox, oy = x0 + 40, 262
        _axes(s, ox, oy, 240, 140)
        X = lambda m: ox + m * 8.0          # mango 0..30
        Y = lambda l: oy - l * 2.5          # lime 0..56
        for (a, b, c), col, off in zip(eqs, (BLUE_L, ORANGE_L), (0, 1.6 if k == 1 else 0)):
            m0, m1 = max(0, (c - 55 * b) / a), min(30, c / a)
            s.path([(X(m0), Y((c - a * m0) / b) + off), (X(m1), Y((c - a * m1) / b) + off)], col, 1.6)
        if k == 0:
            s.dot(X(20), Y(10), 4.5, fill=SAND)
            s.text(X(20) + 10, Y(10) - 6, "(20, 10)", size=12, fill=SOFT)
        s.text(ox + 240, oy + 16, "mango price", size=11, fill=MUTED, anchor="end")
        s.text(ox - 6, oy - 146, "lime price", size=11, fill=MUTED)
    return s.render(), "Each bill allows a whole line of price pairs. Both bills are satisfied only where the lines meet.", "Systems of equations as lines"


def vectors():
    s = Svg(W, 300, "A vector is an arrow; the dot product measures alignment", "Left: the order 3 mango and 4 lime drawn as an arrow of length 5. Right: one arrow casts a shadow on another; the dot product is the shadow length times the other arrow's length.")
    ox, oy, u = 70, 262, 44
    _axes(s, ox, oy, 300, 200)
    for i in range(1, 6):
        s.text(ox + i * u, oy + 16, str(i), size=11, fill=MUTED, anchor="middle")
    for j in range(1, 5):
        s.text(ox - 8, oy - j * u + 4, str(j), size=11, fill=MUTED, anchor="end")
    s.add(f'<path d="M{ox} {oy} L{ox + 3 * u} {oy - 4 * u}" stroke="{ORANGE_L}" stroke-width="1.8" fill="none" marker-end="url(#ah)"/>')
    s.line(ox + 3 * u, oy, ox + 3 * u, oy - 4 * u, stroke=RULE)
    s.text(ox + 3 * u + 10, oy - 4 * u + 2, "order = [3, 4]", size=12.5, weight=600, fill=INK)
    s.text(ox + 1.5 * u - 46, oy - 2 * u - 12, "length 5", size=12, fill=SOFT)
    s.text(ox + 3 * u + 8, oy - 2 * u, "4 lime", size=11.5, fill=MUTED)
    s.text(ox + 1.5 * u, oy - 8, "3 mango", size=11.5, fill=MUTED, anchor="middle")
    bx, by = 520, 236
    s.add(f'<path d="M{bx} {by} L{bx + 300} {by}" stroke="{BLUE_L}" stroke-width="1.8" fill="none" marker-end="url(#ah)"/>')
    s.add(f'<path d="M{bx} {by} L{bx + 170} {by - 84}" stroke="{ORANGE_L}" stroke-width="1.8" fill="none" marker-end="url(#ah)"/>')
    s.line(bx + 170, by - 84, bx + 170, by, stroke=RULE)
    s.add(f'<path d="M{bx} {by + 14} L{bx + 170} {by + 14}" stroke="{AQUA_L}" stroke-width="1.6" fill="none"/>')
    s.text(bx + 85, by + 32, "shadow of a on b", size=12, fill=SOFT, anchor="middle")
    s.text(bx + 180, by - 86, "a", size=13, weight=600, fill=INK); s.text(bx + 308, by + 4, "b", size=13, weight=600, fill=INK)
    s.text(bx + 44, by - 10, "angle", size=11.5, fill=MUTED)
    s.box(520, 62, 436, 74, "a . b = shadow of a  x  length of b", ["same direction: large and positive   |   right angle: zero", "opposite direction: negative"], "slate")
    return s.render(), "Cosine similarity is the dot product with both lengths divided out, so only the angle remains.", "Vector as arrow, dot product as shadow"


def transform():
    s = Svg(W, 300, "A matrix moves the whole plane: watch the unit square", "Left: the unit square. Middle: stretched to a two by one rectangle, area 2, determinant 2. Right: squashed onto a line, area 0, determinant 0.")
    def panel(x0, title, sub, pts, kind, fill, u=60):
        s.rect(x0, 58, 300, 224, KINDS[kind][0], KINDS[kind][1])
        s.text(x0 + 14, 82, title, size=13.5, weight=600, fill=INK); s.text(x0 + 14, 100, sub, size=12, fill=MUTED)
        ox, oy = x0 + 60, 262
        _axes(s, ox, oy, 210, 146)
        P = [(ox + x * u, oy - y * u) for x, y in pts]
        s.path(P + [P[0]], SAND, 1.4, fill=fill)
        for (x, y), col in zip(pts[1::2], (BLUE_L, ORANGE_L)):
            s.add(f'<path d="M{ox} {oy} L{ox + x * u} {oy - y * u}" stroke="{col}" stroke-width="1.8" fill="none" marker-end="url(#ah)"/>')
    panel(24, "Before: the unit square", "area 1", [(0, 0), (1, 0), (1, 1), (0, 1)], "slate", "#3a3424")
    panel(342, "Stretch  [[2, 0], [0, 1]]", "area 2, determinant 2, rank 2", [(0, 0), (2, 0), (2, 1), (0, 1)], "green", "#3a3424")
    panel(660, "Squash  [[1, 2], [2, 4]]", "area 0, determinant 0, rank 1", [(0, 0), (1, 2), (3, 6), (2, 4)], "rose", "none", u=23)
    return s.render(), "The two coloured arrows are the matrix's columns: where the unit arrows land. A determinant of 0 means the square has been flattened.", "Matrix as a transformation of the unit square"


def tangent():
    s = Svg(W, 320, "The derivative is the slope of the curve where you stand", "Profit against price is an upside-down U peaking at 30 dollars with profit 800. At 20 dollars the tangent slopes upward with slope 40. At 30 the tangent is flat.")
    ox, oy = 90, 280
    X = lambda p: ox + (p - 10) * 13
    Y = lambda v: oy - v * 0.25
    s.line(ox, oy, X(50), oy, stroke=MUTED, sw=0.8); s.line(ox, oy, ox, Y(880), stroke=MUTED, sw=0.8)
    for p in (10, 20, 30, 40, 50):
        s.text(X(p), oy + 16, str(p), size=11, fill=MUTED, anchor="middle")
    for v in (200, 400, 600, 800):
        s.text(ox - 8, Y(v) + 4, str(v), size=11, fill=MUTED, anchor="end"); s.line(ox, Y(v), X(50), Y(v), stroke=RULE, sw=0.5)
    s.text(X(50), oy + 34, "price per glass ($)", size=11.5, fill=MUTED, anchor="end")
    s.text(ox + 8, Y(880) + 8, "daily profit ($)", size=11.5, fill=MUTED)
    f = lambda p: (p - 10) * (100 - 2 * p)
    s.path([(X(p / 4), Y(f(p / 4))) for p in range(40, 201)], BLUE_L, 1.8)
    s.path([(X(14), Y(600 - 6 * 40)), (X(26), Y(600 + 6 * 40))], ORANGE_L, 1.3)
    s.path([(X(23), Y(800)), (X(37), Y(800))], AQUA_L, 1.3)
    s.dot(X(20), Y(600), 4.5, fill=SAND); s.dot(X(30), Y(800), 4.5, fill=SAND)
    s.text(X(20) - 12, Y(600) - 10, "at $20: slope +40", size=12, fill=SOFT, anchor="end")
    s.text(X(30), Y(800) - 12, "at $30: slope 0, the peak", size=12, weight=600, fill=INK, anchor="middle")
    s.box(700, 70, 256, 96, "Reading the slope", ["positive: raise the price", "negative: lower the price", "zero: you are at a peak or valley"], "slate")
    s.box(700, 182, 256, 76, "Chain rule", ["slope of a chain of steps =", "the slopes multiplied together"], "sand")
    return s.render(), "Follow the slope uphill to maximise profit. Training a model follows the slope downhill to minimise error.", "Derivative as tangent slope"


def bayes():
    s = Svg(W, 344, "Bayes' rule by counting: 10,000 notes through the pen test", "Of 10,000 notes, 100 are fake and 9,900 real. The pen flags 95 fakes and 198 real notes. Of 293 flagged notes, 95 are fake: 32 percent.")
    s.box(390, 58, 200, 52, "10,000 notes", [], "slate", center=True)
    s.arrow([(490, 110), (250, 148)], "1% fake", label_at=(360, 126), curve="v")
    s.arrow([(490, 110), (730, 148)], "99% real", label_at=(620, 126), curve="v")
    s.box(150, 150, 200, 52, "100 fake", [], "rose", center=True)
    s.box(630, 150, 200, 52, "9,900 real", [], "blue", center=True)
    s.arrow([(250, 202), (130, 252)], "95% flagged", label_at=(176, 232), curve="v")
    s.arrow([(250, 202), (370, 252)], "5% missed", label_at=(330, 232), curve="v")
    s.arrow([(730, 202), (610, 252)], "2% flagged", label_at=(656, 232), curve="v")
    s.arrow([(730, 202), (850, 252)], "98% passed", label_at=(812, 232), curve="v")
    s.box(50, 254, 160, 48, "95 flagged", [], "sand", center=True)
    s.box(290, 254, 160, 48, "5 missed", [], "slate", center=True)
    s.box(530, 254, 160, 48, "198 flagged", [], "sand", center=True)
    s.box(770, 254, 160, 48, "9,702 passed", [], "slate", center=True)
    s.text(490, 328, "Flagged in total: 95 + 198 = 293.   Fake among the flagged: 95 / 293 = 32%", size=13, weight=600, fill=INK, anchor="middle")
    return s.render(), "The real notes are so numerous that even a 2% false-alarm rate produces more flags than all the fakes do.", "Bayes rule as a counting tree"


def bell():
    s = Svg(W, 310, "The normal distribution: 68, 95, 99.7", "A bell curve centred on the mean. About 68 percent of values lie within one standard deviation, 95 percent within two, 99.7 percent within three.")
    ox, oy, sx, sy = 490, 232, 96, 420
    X = lambda z: ox + sx * z
    Y = lambda z: oy - sy * math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
    for k, fill in ((3, "#27323d"), (2, "#2d4257"), (1, "#345a7c")):
        pts = [(X(-k), oy)] + [(X(z / 20), Y(z / 20)) for z in range(-20 * k, 20 * k + 1)] + [(X(k), oy)]
        s.path(pts, "none", 0, fill=fill)
    s.path([(X(z / 20), Y(z / 20)) for z in range(-76, 77)], BLUE_L, 1.8)
    s.line(X(-4), oy, X(4), oy, stroke=MUTED, sw=0.8)
    for z, lab in zip(range(-3, 4), ["-3 sd", "-2 sd", "-1 sd", "mean", "+1 sd", "+2 sd", "+3 sd"]):
        s.text(X(z), oy + 16, lab, size=11, fill=MUTED, anchor="middle")
    for k, pct, y in ((1, "68%", 258), (2, "95%", 276), (3, "99.7%", 294)):
        s.line(X(-k), y, X(k), y, stroke=SAND, sw=1)
        s.line(X(-k), y - 4, X(-k), y + 4, stroke=SAND, sw=1); s.line(X(k), y - 4, X(k), y + 4, stroke=SAND, sw=1)
        s.rect(X(0) - 24, y - 9, 48, 18, "#262626", "#262626", rx=0)
        s.text(X(0), y + 4, pct, size=12, weight=600, fill=INK, anchor="middle")
    return s.render(), "A value more than 3 standard deviations from the mean is rare enough to be worth a second look.", "Normal distribution with 68-95-99.7 bands"



def events():
    s = Svg(W, 270, "Or, and, not: three regions of the same picture", "Three panels with two overlapping circles A and B inside a box. The first shades both circles for A or B. The second shades only the overlap for A and B. The third shades everything outside circle A for not A.")
    BG_ = "#262626"
    panels = [("A or B", "P(A) + P(B) − P(A and B)", "o"), ("A and B", "P(A | B) × P(B)", "a"), ("not A", "1 − P(A)", "n")]
    for k, (name, rule, kind) in enumerate(panels):
        x0 = 24 + k * 318
        if kind == "n":
            s.add(f'<rect x="{x0}" y="58" width="300" height="150" rx="4" fill="{BLUE_L}" fill-opacity="0.35"/>')
            s.circle(x0 + 120, 136, 52, "none", BG_, op=1)
        s.rect(x0, 58, 300, 150, "none", "#5d6670", sw=0.8)
        c1, c2, cy, r = x0 + 120, x0 + 186, 136, 52
        if kind == "o":
            s.circle(c1, cy, r, "none", BLUE_L, op=0.4); s.circle(c2, cy, r, "none", BLUE_L, op=0.4)
        if kind == "a":
            s.lens(c1, c2, cy, r, BLUE_L, op=0.6)
        s.circle(c1, cy, r, "#9e9e9e", sw=0.9); s.circle(c2, cy, r, "#9e9e9e", sw=0.9)
        s.text(c1 - 26, cy + 5, "A", size=15, weight=600, fill=INK, anchor="middle")
        s.text(c2 + 26, cy + 5, "B", size=15, weight=600, fill=INK, anchor="middle")
        s.text(x0 + 150, 232, name, size=14, weight=600, fill=INK, anchor="middle")
        s.text(x0 + 150, 252, rule, size=12.5, fill=SAND, anchor="middle")
    return s.render(), "The box is everything that can happen. Each rule of probability measures one shaded region.", "Union, intersection and complement"


FIGURES = {f.__name__: f for f in [lines, vectors, transform, tangent, bayes, bell, events]}
