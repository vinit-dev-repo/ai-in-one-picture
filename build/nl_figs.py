"""Concept diagrams for the NLP sheet."""
from svgkit import Svg, INK, SOFT, MUTED, RULE, SAND, ROSE, KINDS

W = 980
BLUE_L, ORANGE_L, AQUA_L = "#338ced", "#e76624", "#00a888"


def pipeline():
    s = Svg(W, 230, "From a sentence to numbers a model can use", "Raw text is split into tokens, each token is looked up to get an id, the ids become a vector, and the vector goes into a model that outputs a prediction.")
    s.box(24, 76, 170, 84, "Raw text", ["'The tea is fresh!'"], "slate")
    s.arrow([(194, 118), (232, 118)], badge=1)
    s.box(234, 76, 170, 84, "Tokens", ["the | tea | is | fresh"], "blue")
    s.arrow([(404, 118), (442, 118)], badge=2)
    s.box(444, 76, 150, 84, "Ids", ["27, 25, 14, 12", "from the vocabulary"], "teal")
    s.arrow([(594, 118), (632, 118)], badge=3)
    s.box(634, 76, 160, 84, "Vector", ["counts, TF-IDF", "or embeddings"], "sand")
    s.arrow([(794, 118), (832, 118)], badge=4)
    s.box(834, 76, 122, 84, "Model", ["happy: 0.93"], "rose")
    s.text(24, 198, "Every NLP system, from a spam filter to a chatbot, starts with these steps. Only the last two have changed.", size=13, fill=MUTED)
    return s.render(), "Tokenise, look up, vectorise, predict.", "Text to numbers pipeline"


def embed():
    s = Svg(W, 300, "Embeddings place words so that similar ones are neighbours", "A scatter of words in two dimensions. Positive tea words cluster together, complaint words cluster elsewhere, and delivery words form a third group. A separate panel shows vector arithmetic: Delhi minus India plus Japan lands on Tokyo.")
    ox, oy = 60, 270
    s.line(ox, oy, 520, oy, stroke=MUTED, sw=0.8); s.line(ox, oy, ox, 70, stroke=MUTED, sw=0.8)
    groups = [(AQUA_L, [("fresh", 130, 110), ("aromatic", 180, 90), ("smooth", 150, 150), ("lovely", 220, 130)]),
              (ORANGE_L, [("stale", 380, 210), ("bitter", 430, 180), ("weak", 400, 240), ("poor", 460, 225)]),
              (BLUE_L, [("delivery", 300, 100), ("packaging", 350, 80), ("fast", 280, 140)])]
    for col, pts in groups:
        for w, x, y in pts:
            s.dot(x, y, 4, fill=col)
            s.text(x + 9, y + 4, w, size=12, fill=SOFT)
    s.text(60, 62, "a 2-D picture of a many-dimensional space", size=12, fill=MUTED)
    s.group(580, 58, 376, 226, "Directions carry meaning")
    pts = {"India": (640, 240), "Delhi": (640, 130), "Japan": (840, 240), "Tokyo": (840, 130)}
    for w, (x, y) in pts.items():
        s.dot(x, y, 4.5, fill=SAND)
        s.text(x + 10, y + (18 if y > 200 else -10), w, size=12.5, weight=600, fill=INK)
    s.arrow([(640, 232), (640, 140)], "capital of", label_at=(690, 190))
    s.arrow([(840, 232), (840, 140)], "capital of", label_at=(890, 190))
    s.arrow([(650, 240), (830, 240)], "move to Japan", label_at=(740, 262))
    s.text(740, 96, "Delhi - India + Japan = Tokyo", size=12.5, fill=SOFT, anchor="middle")
    return s.render(), "Nearness means similar use. The same step in the same direction means the same relationship.", "Word embedding space"


def rnn():
    s = Svg(W, 270, "An RNN unrolled: one step per word, the same weights each time", "Four copies of the same RNN cell in a row. Each receives one word and the hidden state from the previous cell, and passes an updated hidden state to the next. The final state summarises the sentence.")
    words = ["the", "tea", "not", "fresh"]
    for k, w in enumerate(words):
        x = 150 + k * 190
        s.box(x, 96, 130, 64, "RNN cell", ["same weights"], "blue", center=True)
        s.box(x + 15, 206, 100, 40, w, [], "slate", center=True)
        s.arrow([(x + 65, 206), (x + 65, 162)])
        if k < 3:
            s.arrow([(x + 130, 128), (x + 188, 128)], f"h{k + 1}", label_at=(x + 159, 122))
    s.box(24, 106, 84, 44, "h0 = 0", [], "slate", center=True)
    s.arrow([(108, 128), (148, 128)])
    s.arrow([(850, 128), (890, 128)])
    s.box(892, 96, 64, 64, "h4", [], "sand", center=True)
    s.text(924, 182, "summary", size=11.5, fill=MUTED, anchor="middle")
    s.text(24, 76, "the hidden state h is the running summary, updated after every word", size=12.5, fill=MUTED)
    return s.render(), "Everything the network knows about the sentence so far must fit in h. That is its strength and its limit.", "Unrolled RNN"


def attention():
    s = Svg(W, 290, "Attention is a soft lookup", "A query is compared with two keys. The match scores become weights 0.67 and 0.33 through softmax. The output is the weighted mix of the two values, 13.3.")
    s.box(24, 118, 150, 64, "Query", ["[1, 0]"], "sand", center=True)
    s.arrow([(174, 138), (258, 100)], "match?", label_at=(216, 92), curve="h")
    s.arrow([(174, 162), (258, 200)], "match?", label_at=(216, 222), curve="h")
    s.box(260, 68, 170, 64, "Key 1: [1, 0]", ["score 1 / sqrt(2) = 0.71"], "blue")
    s.box(260, 168, 170, 64, "Key 2: [0, 1]", ["score 0"], "blue")
    s.arrow([(430, 100), (498, 100)]); s.arrow([(430, 200), (498, 200)])
    s.box(500, 68, 130, 64, "weight 0.67", [], "teal", center=True)
    s.box(500, 168, 130, 64, "weight 0.33", [], "teal", center=True)
    s.text(565, 154, "softmax", size=11.5, fill=MUTED, anchor="middle")
    s.arrow([(630, 100), (668, 100)], "x"); s.arrow([(630, 200), (668, 200)], "x")
    s.box(670, 68, 110, 64, "Value 10", [], "slate", center=True)
    s.box(670, 168, 110, 64, "Value 20", [], "slate", center=True)
    s.arrow([(780, 100), (838, 138)], curve="h"); s.arrow([(780, 200), (838, 162)], curve="h")
    s.box(840, 118, 116, 64, "Output 13.3", [], "rose", center=True)
    s.text(24, 268, "0.67 x 10 + 0.33 x 20 = 13.3.   In self-attention, every word is a query, a key and a value at once.", size=13, fill=MUTED)
    return s.render(), "A hard lookup returns one value. Attention returns a blend, weighted by how well each key matches.", "Attention as a soft lookup"


def block():
    s = Svg(W, 250, "One transformer block", "Token vectors with positions enter. Multi-head self-attention lets tokens exchange information; the input is added back and normalised. A feed-forward layer processes each token; again the input is added back and normalised.")
    s.box(24, 96, 150, 84, "Token vectors", ["+ positions"], "slate")
    s.arrow([(174, 138), (212, 138)])
    s.box(214, 96, 180, 84, "Self-attention", ["several heads: tokens", "look at each other"], "blue")
    s.arrow([(394, 138), (432, 138)])
    s.box(434, 96, 130, 84, "Add & norm", ["input added back"], "teal")
    s.arrow([(564, 138), (602, 138)])
    s.box(604, 96, 170, 84, "Feed-forward", ["each token", "processed alone"], "sand")
    s.arrow([(774, 138), (812, 138)])
    s.box(814, 96, 142, 84, "Add & norm", ["to the next block"], "teal")
    s.arrow([(193, 138), (193, 78), (499, 78), (499, 94)], "shortcut", label_at=(346, 74))
    s.arrow([(583, 138), (583, 78), (885, 78), (885, 94)], "shortcut", label_at=(734, 74))
    s.text(24, 222, "Stack this block many times. Attention moves information between tokens; the feed-forward layer digests it.", size=13, fill=MUTED)
    return s.render(), "The two shortcuts are residual connections, the same trick that made very deep image networks trainable.", "Transformer block"


def families():
    s = Svg(W, 250, "Three families of transformer", "Encoder-only models read the whole text in both directions and suit understanding tasks. Decoder-only models read left to right and generate text. Encoder-decoder models read one text and write another.")
    s.box(24, 62, 300, 150, "Encoder-only", ["sees the whole text, both ways", "trained to fill in hidden words", "for: classify, tag, search, embed", "BERT, RoBERTa, DeBERTa"], "blue")
    s.box(340, 62, 300, 150, "Decoder-only", ["sees only what came before", "trained to predict the next token", "for: writing, chat, and with", "prompting, almost anything", "GPT, Llama, Claude, Gemini"], "sand")
    s.box(656, 62, 300, 150, "Encoder-decoder", ["encoder reads, decoder writes", "trained to turn text into text", "for: translate, summarise", "T5, BART"], "teal")
    s.text(24, 236, "The difference is what each token is allowed to look at. The blocks inside are nearly the same.", size=13, fill=MUTED)
    return s.render(), "Today's large language models are decoder-only transformers.", "Encoder, decoder and encoder-decoder transformers"


FIGURES = {f.__name__: f for f in [pipeline, embed, rnn, attention, block, families]}
