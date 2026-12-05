"""Concept diagrams for the Generative AI sheet."""
from svgkit import Svg, INK, SOFT, MUTED, RULE, SAND, ROSE, KINDS

W = 980


def nexttoken():
    s = Svg(W, 270, "An LLM writes one token at a time", "The text so far is split into tokens and fed to the model, which outputs a probability for every possible next token. One token is picked and appended, and the loop repeats.")
    s.box(24, 78, 190, 84, "Text so far", ["'The warranty period", "is two'"], "slate")
    s.arrow([(214, 120), (252, 120)], badge=1)
    s.box(254, 78, 150, 84, "Tokens", ["pieces of words,", "as id numbers"], "blue")
    s.arrow([(404, 120), (442, 120)], badge=2)
    s.box(444, 78, 150, 84, "The model", ["a very large", "transformer"], "sand")
    s.arrow([(594, 120), (632, 120)], badge=3)
    s.box(634, 78, 170, 84, "Probabilities", ["years 0.67, months 0.24", "weeks 0.09, ..."], "teal")
    s.arrow([(804, 120), (842, 120)], badge=4)
    s.box(844, 78, 112, 84, "Pick one", ["' years'"], "rose")
    s.arrow([(900, 162), (900, 212), (119, 212), (119, 164)], "append it to the text and go round again, until an end token", label_at=(510, 206))
    s.text(24, 250, "Nothing is looked up. Each step is one prediction of what text is likely to come next.", size=13, fill=MUTED)
    return s.render(), "A 200-word answer is a few hundred trips round this loop.", "Next-token prediction loop"


def prompt():
    s = Svg(W, 300, "The anatomy of a prompt", "A prompt stacked in order: role and task, rules, context fenced in tags, a few examples, the question, and the required output format. An arrow leads to the model and its answer.")
    rows = [("Role and task", "who the model is helping, and the job", "blue"), ("Rules", "what to use, and what to do when unsure", "rose"),
            ("Context, fenced in tags", "the retrieved policy text", "teal"), ("Examples", "one to five samples of a good answer", "slate"),
            ("The question", "the customer's own words", "sand"), ("Output format", "length, structure, citations", "green")]
    for k, (name, sub, kind) in enumerate(rows):
        y = 60 + k * 38
        fill, stroke = KINDS[kind]
        s.rect(24, y, 560, 32, fill, stroke)
        s.text(40, y + 21, name, size=13.5, weight=600, fill=INK)
        s.text(250, y + 21, sub, size=12.5, fill="#d6d6d6")
    s.arrow([(584, 174), (660, 174)], "sent as one", label_at=(622, 166))
    s.box(662, 132, 130, 84, "The model", ["sees only this"], "sand", center=True)
    s.arrow([(792, 174), (838, 174)])
    s.box(840, 132, 116, 84, "Answer", ["in the shape", "you asked for"], "slate")
    s.text(662, 250, "Anything not in the prompt", size=12.5, fill=MUTED); s.text(662, 268, "does not exist for the model.", size=12.5, fill=MUTED)
    return s.render(), "Stable parts (role, rules, long context) go first, so they can be cached; the changing question goes last.", "Parts of a prompt"


def rag():
    s = Svg(W, 330, "RAG: look it up first, then answer", "Top lane, done once: documents are split into chunks, embedded, and stored in a vector index. Bottom lane, per question: the question is embedded, the closest chunks are retrieved, placed in the prompt, and the model answers with citations.")
    s.group(24, 56, 932, 112, "Indexing: done once, and again when documents change")
    s.box(44, 84, 180, 66, "Documents", ["the policy manual"], "slate")
    s.arrow([(224, 117), (262, 117)], badge=1)
    s.box(264, 84, 180, 66, "Split into chunks", ["with a little overlap"], "blue")
    s.arrow([(444, 117), (482, 117)], badge=2)
    s.box(484, 84, 180, 66, "Embed each chunk", ["text becomes a vector"], "teal")
    s.arrow([(664, 117), (702, 117)], badge=3)
    s.box(704, 84, 232, 66, "Vector index", ["vectors + text + metadata"], "sand")
    s.group(24, 190, 932, 122, "Answering: every question")
    s.box(44, 220, 150, 72, "Question", ["from the customer"], "slate")
    s.arrow([(194, 256), (226, 256)], badge=4)
    s.box(228, 220, 170, 72, "Retrieve", ["closest chunks", "to the question"], "teal")
    s.arrow([(398, 256), (430, 256)], badge=5)
    s.box(432, 220, 170, 72, "Augment", ["put the chunks", "into the prompt"], "blue")
    s.arrow([(602, 256), (634, 256)], badge=6)
    s.box(636, 220, 150, 72, "Generate", ["the model reads", "and answers"], "sand")
    s.arrow([(786, 256), (812, 256)])
    s.box(814, 220, 122, 72, "Answer", ["with sources"], "green")
    s.arrow([(820, 150), (820, 178), (313, 178), (313, 218)], "search here", label_at=(566, 174))
    return s.render(), "The model answers from text placed in front of it, not from memory. Updating knowledge means updating the index.", "RAG pipeline"


def hybrid():
    s = Svg(W, 280, "Hybrid retrieval: two searches, one shortlist", "The question goes to keyword search and to vector search in parallel. Their rankings are fused, a reranker rescoring the fused list keeps the best few, and those go to the model.")
    s.box(24, 118, 150, 64, "Question", [], "slate", center=True)
    s.arrow([(174, 138), (238, 96)], curve="h"); s.arrow([(174, 162), (238, 206)], curve="h")
    s.box(240, 62, 210, 68, "Keyword search (BM25)", ["exact words, codes, names"], "blue")
    s.box(240, 172, 210, 68, "Vector search", ["meaning, paraphrase"], "teal")
    s.arrow([(450, 96), (514, 138)], "top 30", label_at=(482, 88), curve="h")
    s.arrow([(450, 206), (514, 162)], "top 30", label_at=(482, 226), curve="h")
    s.box(516, 118, 130, 64, "Fuse (RRF)", ["merge rankings"], "sand")
    s.arrow([(646, 150), (684, 150)], badge=1)
    s.box(686, 118, 130, 64, "Rerank", ["score each closely"], "rose")
    s.arrow([(816, 150), (854, 150)], "top 5", label_at=(835, 142))
    s.box(856, 118, 100, 64, "Model", [], "slate", center=True)
    s.text(24, 266, "Each search catches what the other misses. The reranker is slower and more accurate, so it only sees the shortlist.", size=13, fill=MUTED)
    return s.render(), "Wide and cheap first, narrow and careful second: the same funnel as recommender systems.", "Hybrid search with reranking"


def tools():
    s = Svg(W, 300, "Tool use: the model asks, your code acts", "Five numbered steps between three lanes. The app sends the question and tool descriptions to the model. The model replies with a tool call. The app runs the function against the order system and gets a result. The app sends the result to the model. The model writes the final answer.")
    cols = [("Your app", 150, "blue"), ("The model", 490, "sand"), ("Order system", 830, "teal")]
    for name, x, kind in cols:
        s.box(x - 90, 58, 180, 40, name, [], kind, center=True)
        s.line(x, 98, x, 282, stroke="#5d6670", sw=0.8)
    def msg(y, x1, x2, text, n):
        s.arrow([(x1, y), (x2, y)])
        s.text((x1 + x2) / 2, y - 8, text, size=12, fill=SOFT, anchor="middle")
        if n:
            s.badge(min(x1, x2) + 16, y, n)
    msg(126, 150, 490, "question + descriptions of the tools", 1)
    msg(160, 490, 150, "tool call: get_order(order_id='1042')", 2)
    msg(194, 150, 830, "your code checks the call, then runs it", 3)
    msg(228, 830, 150, "result: mixer, delivered", None)
    msg(262, 150, 490, "the result, as a new message", 4)
    s.text(490, 284, "then the model writes the final answer", size=12, fill=MUTED, anchor="middle")
    return s.render(), "The model never touches the order system. It can only ask, and your code decides whether to do it.", "Tool calling sequence"


def agent():
    s = Svg(W, 300, "An agent is a model in a loop with tools", "A goal enters the loop. The model decides the next step, your code acts by running a tool, the result is observed and added to the context, and the loop repeats until the model gives a final answer or a limit is reached.")
    s.box(24, 110, 140, 70, "Goal", ["from the user"], "slate")
    s.arrow([(164, 145), (212, 145)])
    s.box(214, 100, 190, 90, "Decide", ["the model picks:", "a tool call, or the answer"], "sand")
    s.arrow([(404, 130), (462, 130)], "tool call", 1, label_at=(433, 122))
    s.box(464, 100, 170, 90, "Act", ["your code checks", "and runs the tool"], "blue")
    s.arrow([(634, 145), (682, 145)], badge=2)
    s.box(684, 100, 170, 90, "Observe", ["the result joins", "the context"], "teal")
    s.arrow([(769, 190), (769, 236), (309, 236), (309, 192)], "go round again", label_at=(540, 230))
    s.arrow([(309, 100), (309, 80), (905, 80), (905, 108)], "final answer", label_at=(608, 76))
    s.box(866, 110, 90, 70, "Done", [], "green", center=True)
    s.note(24, 252, 932, 34, "Always: a step limit, a spend limit, a log of every action, and a person's approval before anything irreversible.", [])
    return s.render(), "Tools, memory, plans and sub-agents all hang off this one loop.", "Agent loop"


def ladder():
    s = Svg(W, 262, "Climb only as far as you need", "Four steps of increasing effort: prompting, then RAG, then tools and agents, then fine-tuning, each with what it adds.")
    steps = [("1. Prompting", ["clear instructions,", "examples, a format", "effort: minutes"], "blue", 152),
             ("2. RAG", ["your documents,", "looked up per question", "effort: days"], "teal", 138),
             ("3. Tools and agents", ["live data and actions,", "multi-step tasks", "effort: days to weeks"], "sand", 124),
             ("4. Fine-tuning", ["a fixed style or", "narrow skill, built in", "effort: weeks + upkeep"], "rose", 110)]
    for k, (name, lines, kind, y) in enumerate(steps):
        x = 24 + k * 236
        s.box(x, y - 48, 224, 100, name, lines, kind)
    s.text(24, 240, "Each step adds cost and things that can go wrong. Move up only when a measured failure calls for it.", size=13, fill=MUTED)
    return s.render(), "Most assistants that work well are a good prompt plus retrieval plus a few tools.", "Prompting, RAG, tools, fine-tuning ladder"



def relevant():
    s = Svg(W, 330, "Retrieval scored as an overlap", "A Venn diagram. One circle holds the 4 passages that should be found for a question, the other the 5 passages the search returned. They share 3. One relevant passage was missed and two returned passages are noise.")
    s.rect(40, 58, 560, 254, "none", "#5d6670", sw=0.8)
    s.text(54, 300, "all passages in the manual", size=11.5, weight=600, fill=MUTED)
    s.circle(265, 190, 92, KINDS["blue"][1], "#338ced")
    s.circle(385, 190, 92, SAND, SAND, op=0.16)
    s.text(215, 90, "Should be found: 4", size=13, weight=600, fill=INK, anchor="middle")
    s.text(440, 90, "Retrieved (top 5)", size=13, weight=600, fill=INK, anchor="middle")
    for x, n, lab in ((218, "1", "missed"), (325, "3", "found"), (432, "2", "noise")):
        s.text(x, 190, n, size=24, weight=600, fill=INK, anchor="middle")
        s.text(x, 210, lab, size=11.5, fill=SOFT, anchor="middle")
    s.box(630, 58, 326, 84, "Recall@5 = 3 / 4 = 0.75", ["overlap ÷ what should be found", "a miss here cannot be fixed later"], "blue")
    s.box(630, 152, 326, 84, "Precision@5 = 3 / 5 = 0.60", ["overlap ÷ what was retrieved", "noise costs tokens and distracts"], "sand")
    s.box(630, 246, 326, 66, "Raise k", ["recall rises, precision falls: rerank to fix"], "slate")
    return s.render(), "The model can only answer from what was retrieved, so recall comes first. Reranking then removes the noise.", "Recall and precision of retrieval as a Venn diagram"


FIGURES = {f.__name__: f for f in [nexttoken, prompt, rag, hybrid, tools, agent, ladder, relevant]}
