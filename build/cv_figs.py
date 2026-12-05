"""Concept diagrams for the Computer Vision sheet."""
from svgkit import Svg, INK, SOFT, MUTED, RULE, SAND, ROSE, KINDS

W = 980


def _grid(s, x0, y0, cell, values, fill_fn, text_fill=INK, size=11.5):
    for r, row in enumerate(values):
        for c, v in enumerate(row):
            s.rect(x0 + c * cell, y0 + r * cell, cell, cell, fill_fn(v), "#5d6670", sw=0.7, rx=0)
            s.text(x0 + c * cell + cell / 2, y0 + r * cell + cell / 2 + 4, str(v), size=size, fill=text_fill, anchor="middle")


def pixels():
    s = Svg(W, 284, "A photo is a grid of numbers, three layers deep", "A small grey image shown as a grid of brightness values from 0 to 255, and a colour image shown as three stacked grids for red, green and blue.")
    grey = lambda v: f"#{int(40 + v * 0.7):02x}{int(40 + v * 0.7):02x}{int(40 + v * 0.7):02x}"
    vals = [[0, 60, 120, 255], [30, 90, 200, 180], [60, 140, 220, 100], [20, 80, 160, 40]]
    s.text(24, 76, "Grey image: one number per pixel", size=13, weight=600, fill=INK)
    for r, row in enumerate(vals):
        for c, v in enumerate(row):
            s.rect(24 + c * 40, 90 + r * 40, 40, 40, grey(v), "#5d6670", sw=0.7, rx=0)
            s.text(44 + c * 40, 115 + r * 40, str(v), size=11.5, fill="#ffffff" if v < 150 else "#000000", anchor="middle")
    s.text(24, 270, "shape (4, 4)   0 = black, 255 = white", size=12, fill=MUTED)
    s.arrow([(204, 170), (300, 170)], "colour adds", label_at=(252, 164))
    s.text(320, 76, "Colour image: three numbers per pixel", size=13, weight=600, fill=INK)
    for k, (name, kind) in enumerate([("blue", "blue"), ("green", "green"), ("red", "rose")]):
        x0, y0 = 380 - k * 22, 96 + k * 22
        fill, stroke = KINDS[kind]
        s.rect(x0, y0, 150, 110, fill, stroke)
        s.text(x0 + 10, y0 + 104, f"{name} channel", size=11.5, fill=SOFT)
    s.text(320, 270, "shape (height, width, 3)", size=12, fill=MUTED)
    s.box(600, 90, 356, 62, "One pure red pixel", ["[255, 0, 0]  = lots of red, no green, no blue"], "slate")
    s.box(600, 166, 356, 62, "First step before any network", ["divide by 255 so values run from 0 to 1"], "sand")
    return s.render(), "Everything in computer vision is arithmetic on these grids.", "Image as grids of numbers"


def conv():
    s = Svg(W, 300, "Convolution: slide a small filter, multiply and add", "A three by three filter sits on the top-left patch of a four by four image. Matching entries are multiplied and summed to give 30, which goes into the top-left cell of the output.")
    img = [[10, 10, 0, 0]] * 4
    ker = [[1, 0, -1]] * 3
    s.text(24, 76, "Image (4 x 4)", size=13, weight=600, fill=INK)
    _grid(s, 24, 90, 36, img, lambda v: "#3a3424" if v else "#2f3338")
    s.rect(24, 90, 108, 108, "none", "#f7d794", sw=1.6, rx=0)
    s.text(24, 254, "the outlined patch is under the filter", size=12, fill=MUTED)
    s.text(236, 150, "x", size=18, weight=600, fill=INK, anchor="middle")
    s.text(300, 76, "Filter (3 x 3)", size=13, weight=600, fill=INK)
    _grid(s, 300, 90, 36, ker, lambda v: {1: "#25382b", 0: "#2f3338", -1: "#3c2931"}[v])
    s.text(300, 254, "looks for: bright left, dark right", size=12, fill=MUTED)
    s.arrow([(408, 144), (510, 144)], "multiply, add", label_at=(459, 138))
    s.box(512, 92, 250, 104, "One stop of the filter", ["left column: 10 + 10 + 10 = 30", "middle x 0 = 0,  right: 0 x -1 = 0", "total = 30"], "slate")
    s.arrow([(762, 144), (812, 144)])
    s.text(814, 76, "Output (2 x 2)", size=13, weight=600, fill=INK)
    _grid(s, 814, 112, 50, [[30, 30], [30, 30]], lambda v: "#27323d", size=13)
    s.rect(814, 112, 50, 50, "none", "#f7d794", sw=1.6, rx=0)
    s.text(24, 284, "Move the filter one step and repeat. Large numbers in the output mark where the pattern was found.", size=13, fill=MUTED)
    return s.render(), "The output is called a feature map: a map of where one particular pattern appears.", "Convolution worked example"


def cnn():
    s = Svg(W, 250, "The standard CNN layout", "An image passes through convolution and ReLU, then pooling, then a second convolution and pooling, is flattened, and ends in a dense layer with softmax that outputs class probabilities.")
    steps = [("Image", ["224 x 224 x 3"], "slate"), ("Conv + ReLU", ["learned filters", "find edges"], "blue"), ("Pool", ["halve the size", "112 x 112"], "teal"),
             ("Conv + ReLU", ["combine edges", "into shapes"], "blue"), ("Pool", ["halve again", "56 x 56"], "teal"), ("Flatten", ["or global", "average pool"], "slate"),
             ("Dense + softmax", ["one probability", "per class"], "rose")]
    x = 24
    for k, (name, lines, kind) in enumerate(steps):
        w = 120 if k < 6 else 132
        s.box(x, 76, w, 92, name, lines, kind)
        if k < 6:
            s.arrow([(x + w, 122), (x + w + 10, 122)])
        x += w + 12
    s.text(24, 204, "Going right: the picture gets smaller, the number of channels grows, and the features get more abstract.", size=13, fill=MUTED)
    s.text(24, 226, "edges  ->  textures and corners  ->  petals and leaves  ->  'this is a rose'", size=13, fill=SOFT)
    return s.render(), "Convolution layers extract features; the final dense layer turns them into a decision.", "CNN pipeline"


def residual():
    s = Svg(W, 250, "The residual block: learn the change, keep a shortcut", "The input x goes through two convolution layers to produce F of x. A shortcut carries x around them. The two are added, giving x plus F of x.")
    s.box(24, 110, 130, 60, "input x", [], "slate", center=True)
    s.arrow([(154, 140), (222, 140)])
    s.box(224, 96, 170, 88, "Conv + norm + ReLU", ["first layer"], "blue")
    s.arrow([(394, 140), (442, 140)])
    s.box(444, 96, 170, 88, "Conv + norm", ["second layer", "together: F(x)"], "blue")
    s.arrow([(614, 140), (680, 140)])
    s.add(f'<circle cx="702" cy="140" r="20" fill="{KINDS["sand"][0]}" stroke="{KINDS["sand"][1]}" stroke-width="1"/>')
    s.text(702, 146, "+", size=20, weight=600, fill=INK, anchor="middle")
    s.arrow([(722, 140), (790, 140)])
    s.box(792, 110, 164, 60, "x + F(x), then ReLU", [], "green", center=True)
    s.arrow([(188, 140), (188, 76), (702, 76), (702, 118)], "shortcut: x passes straight through", label_at=(445, 72))
    s.text(24, 224, "If the layers have nothing useful to add, F(x) can stay near zero. Gradients flow back along the shortcut untouched.", size=13, fill=MUTED)
    return s.render(), "This one idea is why networks went from about 20 layers to hundreds.", "Residual block"


def detect():
    s = Svg(W, 300, "Detection: measure overlap, then remove duplicate boxes", "Left: two overlapping boxes with the shared area highlighted; IoU is the shared area divided by the total covered area. Right: three overlapping boxes on one object reduced to the single highest-scoring box.")
    s.group(24, 58, 440, 226, "IoU = overlap / union")
    u = 26
    ox, oy = 70, 100
    s.rect(ox, oy, 4 * u, 4 * u, "#27323d", "#5b8db8", rx=0)
    s.rect(ox + 2 * u, oy + 2 * u, 4 * u, 4 * u, "#3d2f22", "#e67e22", rx=0)
    s.rect(ox + 2 * u, oy + 2 * u, 2 * u, 2 * u, "#f7d794", "#f7d794", rx=0)
    s.text(ox + 6, oy + 18, "A: area 16", size=12, fill=SOFT)
    s.text(ox + 6 * u - 6, oy + 6 * u - 8, "B: area 16", size=12, fill=SOFT, anchor="end")
    s.text(ox + 3 * u, oy + 3 * u + 4, "4", size=13, weight=700, fill="#000000", anchor="middle")
    s.text(260, 150, "overlap = 4", size=13, fill=SOFT)
    s.text(260, 172, "union = 16 + 16 - 4 = 28", size=13, fill=SOFT)
    s.text(260, 200, "IoU = 4 / 28 = 0.14", size=14, weight=600, fill=INK)
    s.text(260, 226, "0.5 or more usually counts", size=12, fill=MUTED); s.text(260, 244, "as a correct detection", size=12, fill=MUTED)
    s.group(500, 58, 456, 226, "Non-max suppression: one box per object")
    for dx, dy, sc in ((0, 0, "0.90"), (10, -8, "0.75"), (-6, 12, "0.60")):
        s.rect(540 + dx, 108 + dy, 110, 130, "none", "#e67e22" if sc == "0.90" else "#7d8998", sw=1.4 if sc == "0.90" else 0.8, rx=0)
    s.text(595, 96, "three boxes, one pot", size=12, fill=MUTED, anchor="middle")
    s.arrow([(680, 172), (780, 172)], "keep the best,", label_at=(730, 162))
    s.text(730, 190, "drop its overlaps", size=11.5, fill=MUTED, anchor="middle")
    s.rect(800, 108, 110, 130, "none", "#e67e22", sw=1.4, rx=0)
    s.text(855, 96, "score 0.90 kept", size=12, fill=SOFT, anchor="middle")
    return s.render(), "IoU is used twice: to judge predictions against the truth, and inside NMS to spot duplicates.", "IoU and non-max suppression"


def patches():
    s = Svg(W, 260, "A vision transformer reads an image as a sentence of patches", "An image is cut into a grid of patches. Each patch is flattened to a vector, given a position tag, and the sequence of patch vectors is fed to a transformer that outputs a class.")
    s.text(24, 76, "Image cut into patches", size=13, weight=600, fill=INK)
    for r in range(4):
        for c in range(4):
            s.rect(24 + c * 34, 90 + r * 34, 34, 34, ["#27323d", "#21383a", "#3a3424", "#2f3338"][(r + c) % 4], "#5d6670", sw=0.7, rx=0)
    s.text(24, 248, "224 x 224 image, 16 x 16 patches: 196 patches", size=12, fill=MUTED)
    s.arrow([(160, 158), (214, 158)], badge=1)
    s.box(216, 112, 190, 92, "Flatten each patch", ["16 x 16 x 3 = 768 numbers", "then a linear layer"], "blue")
    s.arrow([(406, 158), (460, 158)], badge=2)
    s.box(462, 112, 170, 92, "Add position", ["a tag saying where", "the patch came from"], "teal")
    s.arrow([(632, 158), (686, 158)], badge=3)
    s.box(688, 112, 150, 92, "Transformer", ["every patch looks", "at every other"], "sand")
    s.arrow([(838, 158), (870, 158)])
    s.box(872, 126, 84, 64, "Class", [], "rose", center=True)
    return s.render(), "No convolutions: the network learns which patches matter to each other through attention.", "Vision transformer patches"



def morph():
    s = Svg(W, 290, "Erosion shrinks, dilation grows, opening removes specks", "Four pixel grids. The original has a five by five white block and one stray white pixel. Erosion leaves a three by three block and no stray pixel. Dilation makes a seven by seven block and enlarges the stray pixel. Opening returns the five by five block without the stray pixel.")
    n = 9
    orig = [[1 if 2 <= r <= 6 and 2 <= c <= 6 else 0 for c in range(n)] for r in range(n)]
    orig[0][8] = 1
    def near(g, r, c): return [g[i][j] if 0 <= i < n and 0 <= j < n else None for i in (r - 1, r, r + 1) for j in (c - 1, c, c + 1)]
    erode = lambda g: [[int(all(v == 1 for v in near(g, r, c))) for c in range(n)] for r in range(n)]
    dilate = lambda g: [[int(any(v == 1 for v in near(g, r, c))) for c in range(n)] for r in range(n)]
    grids = [("Original", "a block and a stray speck", orig), ("Erosion", "keep a pixel only if the stamp fits", erode(orig)),
             ("Dilation", "switch on anything the stamp touches", dilate(orig)), ("Opening", "erode, then dilate", dilate(erode(orig)))]
    for k, (name, words, g) in enumerate(grids):
        x0, y0, c = 56 + k * 232, 70, 16
        for r in range(n):
            for j in range(n):
                on = g[r][j]
                s.add(f'<rect x="{x0 + j * c}" y="{y0 + r * c}" width="{c}" height="{c}" fill="{"#efefef" if on else "#2f3338"}" stroke="#262626" stroke-width="1"/>')
        s.text(x0 + 72, 240, name, size=13.5, weight=600, fill=INK, anchor="middle")
        s.text(x0 + 72, 260, words, size=11.5, fill=SOFT, anchor="middle")
    return s.render(), "The stamp here is a 3 by 3 square. Opening is the standard way to clean a mask without changing the size of what remains.", "Erosion, dilation and opening on a pixel grid"


FIGURES = {f.__name__: f for f in [pixels, conv, cnn, residual, detect, patches, morph]}
