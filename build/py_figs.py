"""Concept diagrams for the Python sheet."""
from svgkit import Svg, INK, SOFT, MUTED, RULE, SAND, KINDS

W = 980


def labels():
    s = Svg(W, 262, "A name is a label stuck on a value", "Left: copies points to 3, then is moved to 2. Right: two names, shelf_a and shelf_b, both point to the same list, so a change through one is seen through the other.")
    s.group(24, 58, 440, 186, "Re-assigning moves the label")
    s.box(44, 96, 130, 52, "copies", [], "sand", center=True)
    s.box(300, 86, 140, 44, "3   (thrown away)", [], "slate", center=True)
    s.box(300, 150, 140, 44, "2", [], "blue", center=True)
    s.arrow([(174, 122), (298, 172)], "now points here", label_at=(236, 198), curve="h")
    s.text(44, 226, "copies = copies - 1", size=12.5, fill=MUTED)
    s.group(500, 58, 456, 186, "Two labels, one list: the Shared Label trap")
    s.box(520, 88, 130, 44, "shelf_a", [], "sand", center=True)
    s.box(520, 156, 130, 44, "shelf_b", [], "sand", center=True)
    s.box(736, 110, 200, 68, "one list", ["['Little Women', 'Faust']"], "rose", center=True)
    s.arrow([(650, 110), (734, 130)], curve="h"); s.arrow([(650, 178), (734, 158)], curve="h")
    s.text(520, 226, "shelf_b = shelf_a   copies nothing", size=12.5, fill=MUTED)
    return s.render(), "Assignment never copies. It only decides which value a name points to.", "Names as labels on values"


def containers():
    s = Svg(W, 250, "Four containers, four jobs", "List: ordered and changeable. Tuple: ordered and fixed. Dictionary: look up a value by its key. Set: unique items with fast membership tests.")
    s.box(24, 62, 222, 128, "list  [ ]", ["ordered, changeable", "['Faust', 'Hobbit', 'Hamlet']", "use: a shelf you add to", "and sort"], "blue")
    s.box(260, 62, 222, 128, "tuple  ( )", ["ordered, fixed", "('Hobbit', 1958)", "use: one record that", "should not change"], "slate")
    s.box(496, 62, 222, 128, "dict  { key: value }", ["look up by name", "{'Faust': 2, 'Hobbit': 0}", "use: the stock book"], "teal")
    s.box(732, 62, 224, 128, "set  { }", ["unique, no order", "{'Ana', 'Rosa'}", "use: who has borrowed?", "remove duplicates"], "sand")
    s.text(24, 222, "Ask two questions: does the order matter, and do I look things up by position or by name?", size=13, fill=MUTED)
    return s.render(), "Choosing the container first usually makes the rest of the code short.", "List, tuple, dict and set"


def loop():
    s = Svg(W, 262, "A for loop: one pass per item", "Take the next item from the list. If it is over 14 days, compute the fine and add it to the total. Go back for the next item. When the list is finished, leave the loop.")
    s.box(24, 76, 190, 84, "Take the next item", ["from days_kept"], "slate")
    s.arrow([(214, 118), (262, 118)], badge=1)
    s.box(264, 76, 200, 84, "Over 14 days?", ["the if question"], "blue")
    s.arrow([(464, 118), (512, 118)], "yes")
    s.box(514, 76, 200, 84, "Work out the fine", ["late days x rate"], "teal")
    s.arrow([(714, 118), (762, 118)], badge=2)
    s.box(764, 76, 192, 84, "Add to the total", ["total += fine"], "sand")
    s.arrow([(860, 160), (860, 210), (119, 210), (119, 162)], "more items left: go round again", label_at=(560, 204))
    s.arrow([(364, 160), (364, 210)], "no", head=False, label_at=(384, 190))
    s.text(24, 244, "When no items are left, the loop ends and the next line after the block runs.", size=13, fill=MUTED)
    return s.render(), "Indentation decides what is inside the loop: everything pushed in under the for line.", "For loop flow"


def function():
    s = Svg(W, 232, "A function: ingredients in, result out", "Arguments go into the function, its steps run in a private workspace, and return hands one result back to the caller.")
    s.box(24, 76, 210, 92, "Arguments", ["days_kept = 21", "loan_days = 14, rate = 2"], "slate")
    s.arrow([(234, 122), (300, 122)], "passed in", 1)
    s.group(302, 60, 370, 126, "def fine(days_kept, loan_days=14, rate=2)")
    s.box(322, 92, 330, 76, "Private workspace (scope)", ["late = max(0, 21 - 14) = 7", "names made here vanish afterwards"], "blue")
    s.arrow([(672, 122), (738, 122)], "return", 2)
    s.box(740, 76, 216, 92, "Result", ["14", "handed back to the caller"], "sand")
    s.text(24, 214, "Defaults fill in any argument the caller leaves out. No return line means the result is None.", size=13, fill=MUTED)
    return s.render(), "Write the steps once inside the function; every call reuses them.", "Function call"


def tryflow():
    s = Svg(W, 272, "try / except: plan for the failure you expect", "The try block runs. If it raises the named error, the except block runs. If nothing went wrong, the else block runs. The finally block always runs.")
    s.box(24, 92, 200, 84, "try", ["the risky step", "int(text)"], "blue")
    s.arrow([(224, 118), (380, 86)], "raised ValueError", label_at=(300, 78), curve="h")
    s.arrow([(224, 150), (380, 182)], "no error", label_at=(300, 216), curve="h")
    s.box(382, 58, 230, 62, "except ValueError", ["explain, recover"], "rose")
    s.box(382, 152, 230, 62, "else", ["use the result"], "green")
    s.arrow([(612, 89), (700, 120)], curve="h"); s.arrow([(612, 183), (700, 152)], curve="h")
    s.box(702, 96, 254, 80, "finally", ["always runs", "close files, release locks"], "sand")
    s.text(24, 250, "An error that no except block names keeps travelling upwards and stops the program.", size=13, fill=MUTED)
    return s.render(), "Catch the narrowest error you can name. Anything unexpected should still be loud.", "Try, except, else, finally"


def classes():
    s = Svg(W, 280, "A class is the blueprint; objects are built from it", "The Book class defines attributes title and copies and a method lend. Two objects built from it each carry their own data. RareBook inherits from Book and replaces lend.")
    s.box(24, 62, 250, 124, "class Book", ["attributes: title, copies", "method: lend()", "the blank index card"], "blue")
    s.arrow([(274, 100), (380, 84)], "build", label_at=(326, 78), curve="h")
    s.arrow([(274, 148), (380, 164)], "build", label_at=(326, 198), curve="h")
    s.box(382, 58, 250, 54, "Book('Faust', copies=2)", [], "teal", center=True)
    s.box(382, 138, 250, 54, "Book('Hobbit', copies=0)", [], "teal", center=True)
    s.text(650, 90, "each object has its own data", size=12.5, fill=MUTED)
    s.text(650, 170, "self means 'this one'", size=12.5, fill=MUTED)
    s.arrow([(149, 186), (149, 214)], "inherits", head=False, label_at=(186, 208))
    s.box(24, 216, 250, 48, "class RareBook(Book)", [], "rose", center=True)
    s.text(292, 246, "keeps title and copies, replaces lend() with a refusal", size=12.5, fill=MUTED)
    return s.render(), "One blueprint, many objects. A subclass reuses the blueprint and changes only what differs.", "Class, objects and inheritance"



def setops():
    s = Svg(W, 300, "Four ways to combine two sets", "Four pairs of overlapping circles for January and February borrowers. Union shades both circles, intersection only the overlap, difference only the part of January outside February, symmetric difference everything except the overlap.")
    BG_, BLUE_ = "#262626", "#338ced"
    ops = [("Union", "january | february", "in either month", "{Ana, Rosa, Mei, Ivan}", "u"),
           ("Intersection", "january & february", "in both months", "{Rosa, Mei}", "i"),
           ("Difference", "january - february", "in January, not February", "{Ana}", "d"),
           ("Symmetric difference", "january ^ february", "in exactly one month", "{Ana, Ivan}", "x")]
    for k, (name, code, words, result, kind) in enumerate(ops):
        x0 = 24 + k * 238
        s.rect(x0, 58, 222, 224, "none", "#5d6670", sw=0.8)
        s.text(x0 + 111, 82, name, size=13.5, weight=600, fill=INK, anchor="middle")
        c1, c2, cy, r = x0 + 84, x0 + 138, 150, 44
        if kind in "udx":
            s.circle(c1, cy, r, "none", BLUE_, op=0.45)
        if kind in "ux":
            s.circle(c2, cy, r, "none", BLUE_, op=0.45)
        if kind in "dxu":
            s.lens(c1, c2, cy, r, BG_, op=1)
        if kind == "u":
            s.lens(c1, c2, cy, r, BLUE_, op=0.45)
        if kind == "i":
            s.lens(c1, c2, cy, r, BLUE_, op=0.6)
        s.circle(c1, cy, r, "#9e9e9e", sw=0.9)
        s.circle(c2, cy, r, "#9e9e9e", sw=0.9)
        s.text(c1 - 22, cy + 4, "Ana", size=10.5, fill=SOFT, anchor="middle")
        s.text((c1 + c2) / 2, cy - 4, "Rosa", size=10.5, fill=SOFT, anchor="middle")
        s.text((c1 + c2) / 2, cy + 11, "Mei", size=10.5, fill=SOFT, anchor="middle")
        s.text(c2 + 22, cy + 4, "Ivan", size=10.5, fill=SOFT, anchor="middle")
        s.text(x0 + 111, 218, code, size=12.5, weight=600, fill=SAND, anchor="middle")
        s.text(x0 + 111, 238, words, size=12, fill=SOFT, anchor="middle")
        s.text(x0 + 111, 262, result, size=12, fill=MUTED, anchor="middle")
    return s.render(), "The left circle is January's borrowers and the right circle February's. Each operator keeps a different region.", "Set operations as Venn diagrams"


FIGURES = {f.__name__: f for f in [labels, containers, loop, function, tryflow, classes, setops]}
