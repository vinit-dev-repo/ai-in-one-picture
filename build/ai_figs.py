"""Concept diagrams for the AI big-picture sheet."""
from svgkit import Svg, INK, SOFT, MUTED, RULE, SAND, ROSE, KINDS

W = 980


def map():
    s = Svg(W, 300, "Where everything fits", "Nested boxes: artificial intelligence contains machine learning, which contains deep learning, which contains generative AI. Beside machine learning, inside AI, sit search and planning, knowledge and rules, and optimisation.")
    s.rect(24, 58, 932, 226, KINDS["slate"][0], KINDS["slate"][1])
    s.text(40, 82, "Artificial intelligence: machines doing things that would need intelligence if a person did them", size=13.5, weight=600, fill=INK)
    s.rect(44, 96, 560, 172, KINDS["blue"][0], KINDS["blue"][1])
    s.text(60, 120, "Machine learning: learn the behaviour from examples", size=13.5, weight=600, fill=INK)
    s.text(60, 140, "regression, trees, clustering, recommenders", size=12, fill="#d6d6d6")
    s.rect(64, 152, 520, 102, KINDS["teal"][0], KINDS["teal"][1])
    s.text(80, 176, "Deep learning: many-layered neural networks", size=13.5, weight=600, fill=INK)
    s.rect(84, 190, 480, 50, KINDS["sand"][0], KINDS["sand"][1])
    s.text(100, 212, "Generative AI: LLMs, image and audio generators", size=13.5, weight=600, fill=INK)
    s.text(100, 230, "RAG and agents are built on these", size=12, fill="#d6d6d6")
    s.box(624, 92, 312, 56, "Search and planning", ["A*, minimax, scheduling"], "slate")
    s.box(624, 154, 312, 56, "Knowledge and rules", ["logic, expert systems, knowledge graphs"], "slate")
    s.box(624, 216, 312, 56, "Optimisation without gradients", ["genetic algorithms, annealing"], "slate")
    return s.render(), "Machine learning is the largest part of AI today, and not the whole of it. Agents combine the left side with the right.", "Map of artificial intelligence"


def search():
    s = Svg(W, 262, "Every search algorithm is one loop; they differ in one choice", "A loop: take a place from the frontier, check if it is the goal, add its unexplored neighbours to the frontier, repeat. A table shows which place each algorithm takes next.")
    s.box(24, 70, 180, 84, "Frontier", ["places found but", "not yet explored"], "slate")
    s.arrow([(204, 112), (242, 112)], badge=1)
    s.box(244, 70, 170, 84, "Take one", ["which one? that is", "the whole difference"], "sand")
    s.arrow([(414, 112), (452, 112)], badge=2)
    s.box(454, 70, 150, 84, "Is it the goal?", ["yes: finished"], "green")
    s.arrow([(604, 112), (642, 112)], "no", 3, label_at=(623, 104))
    s.box(644, 70, 180, 84, "Add its neighbours", ["the ones not", "seen before"], "blue")
    s.arrow([(734, 154), (734, 190), (114, 190), (114, 156)], "repeat", label_at=(424, 184))
    for k, (name, rule) in enumerate([("BFS", "earliest found"), ("DFS", "latest found"), ("Uniform-cost", "lowest cost so far, g"), ("A*", "lowest g + h")]):
        x = 24 + k * 236
        s.rect(x, 208, 224, 40, "#2f3338", "#5d6670", sw=0.8)
        s.text(x + 14, 233, name, size=13, weight=600, fill=INK)
        s.text(x + 210, 233, rule, size=12, fill="#d6d6d6", anchor="end")
    s.box(844, 70, 112, 84, "Path", ["walk back", "from the goal"], "slate")
    return s.render(), "h is the heuristic: an honest guess of the distance still to go.", "Generic search loop"


def minimax():
    s = Svg(W, 300, "Minimax: assume the opponent replies as well as possible", "A game tree. You choose left or right. Left leads to outcomes 3 and 5, of which the opponent picks 3. Right leads to 2 and 9, of which the opponent picks 2. You choose left for a guaranteed 3. The 9 is never examined with alpha-beta pruning.")
    s.box(390, 58, 200, 52, "You: take the max = 3", [], "sand", center=True)
    s.arrow([(490, 110), (270, 150)], "left", label_at=(380, 126), curve="v")
    s.arrow([(490, 110), (710, 150)], "right", label_at=(600, 126), curve="v")
    s.box(180, 152, 180, 52, "Opponent: min = 3", [], "blue", center=True)
    s.box(620, 152, 180, 52, "Opponent: min = 2", [], "blue", center=True)
    for x, v, kind in ((200, "3", "green"), (340, "5", "slate"), (640, "2", "rose"), (780, "9", "slate")):
        s.box(x - 40, 244, 80, 40, v, [], kind, center=True)
    s.arrow([(270, 204), (200, 242)], curve="v"); s.arrow([(270, 204), (340, 242)], curve="v")
    s.arrow([(710, 204), (640, 242)], curve="v"); s.arrow([(710, 204), (780, 242)], curve="v")
    s.text(830, 262, "never looked at:", size=12, fill=MUTED); s.text(830, 280, "2 is already worse than 3", size=12, fill=MUTED)
    s.text(24, 262, "you can be", size=12, fill=MUTED); s.text(24, 280, "held to 3 here", size=12, fill=MUTED)
    return s.render(), "The best move is the one whose worst case is least bad. Pruning skips branches that cannot change it.", "Minimax tree with pruning"


def qlearn():
    s = Svg(W, 262, "Q-learning: adjust expectations by the size of the surprise", "The robot is in a state, picks a move, receives a reward and a new state, computes how surprised it was, and nudges its table of values. Then it repeats from the new state.")
    s.box(24, 76, 150, 84, "State", ["which cell", "am I in?"], "slate")
    s.arrow([(174, 118), (212, 118)], badge=1)
    s.box(214, 76, 170, 84, "Pick a move", ["mostly the best-known,", "sometimes random"], "sand")
    s.arrow([(384, 118), (422, 118)], badge=2)
    s.box(424, 76, 170, 84, "The world replies", ["reward r,", "new state s'"], "teal")
    s.arrow([(594, 118), (632, 118)], badge=3)
    s.box(634, 76, 170, 84, "Surprise", ["r + 0.9 x best(s')", "minus what I expected"], "rose")
    s.arrow([(804, 118), (842, 118)], badge=4)
    s.box(844, 76, 112, 84, "Update Q", ["move part-way", "towards it"], "blue")
    s.arrow([(900, 160), (900, 208), (99, 208), (99, 162)], "continue from the new state", label_at=(500, 202))
    s.text(24, 246, "No map and no teacher: only rewards. Over many trips the table comes to hold the value of every move.", size=13, fill=MUTED)
    return s.render(), "The same update, with a neural network in place of the table, is deep Q-learning.", "Q-learning loop"



def nested():
    s = Svg(W, 408, "Each field sits inside the one before it", "Four nested circles sharing a common bottom point. The largest is artificial intelligence, inside it machine learning, inside that deep learning, and innermost generative AI.")
    cx, bottom = 230, 384
    rings = [(128, "Artificial intelligence", "blue"), (96, "Machine learning", "teal"), (64, "Deep learning", "violet"), (32, "Generative AI", "sand")]
    for r, name, kind in rings:
        s.add(f'<circle cx="{cx}" cy="{bottom - r}" r="{r}" fill="{KINDS[kind][0]}" stroke="{KINDS[kind][1]}" stroke-width="1"/>')
    for r, name, kind in rings:
        top = bottom - 2 * r
        s.text(cx, top + (24 if r > 32 else 36), name if r > 32 else "GenAI", size=12.5 if r > 32 else 12, weight=600, fill=INK, anchor="middle")
    rows = [("Artificial intelligence", "any way of making a machine act intelligently", "search, game playing, rules, planning: this sheet", "blue"),
            ("Machine learning", "the behaviour is learned from data, not written by hand", "regression, trees, clustering: sheet 04", "teal"),
            ("Deep learning", "learning with many-layered neural networks", "vision and language: sheets 05 to 07", "violet"),
            ("Generative AI", "deep networks that produce text, images or sound", "LLMs, RAG and agents: sheet 08", "sand")]
    for k, (name, what, where, kind) in enumerate(rows):
        s.box(450, 58 + k * 84, 506, 78, name, [what, where], kind)
    return s.render(), "Generative AI is a kind of deep learning, which is a kind of machine learning, which is one part of AI. Much of AI is none of the three.", "AI, machine learning, deep learning and generative AI as nested circles"


FIGURES = {f.__name__: f for f in [map, search, minimax, qlearn, nested]}
