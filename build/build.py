"""Build a styled notebook from cell-delimited text parts, run it, save it with outputs.

Usage: python build.py <out.ipynb> <figs_module> <svg_dir> <part1.txt> [part2.txt ...]
Directives, each on its own line:
  #%% md            markdown cell (styled as an OopsToAha panel)
  #%% code          code cell
  #%% plan <title>  plain-language steps before a code cell; body lines are "1. step"
  #%% fig <name>    a diagram from the figs module
"""
import importlib, os, re, sys
import nbformat
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell
from nbclient import NotebookClient
import style

out, figs_mod, svg_dir, parts = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
FIGS = importlib.import_module(figs_mod).FIGURES
os.makedirs(svg_dir, exist_ok=True)
cells, kind, arg, buf, fig_no = [], None, "", [], 0


def flush():
    global fig_no
    text = "\n".join(buf).strip("\n")
    if kind == "code" and text:
        cells.append(new_code_cell(text))
    elif kind == "md" and text:
        if not cells and text.startswith("# "):                      # the very first cell is the cover
            title, sub, rest = text.split("\n", 2)
            lead, _, tail = title[2:].partition(" in ")
            colab = "https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/" + os.path.basename(out)
            cells.append(new_markdown_cell(style.cover(lead, "in " + tail, sub.lstrip("# "), colab)))
            text = rest.strip("\n")
        for chunk in re.split(r"\n(?=# \d+\. )", text):              # every numbered section opens its own cell
            chunk = chunk.strip("\n").removesuffix("---").strip("\n")
            if chunk:
                cells.append(new_markdown_cell(style.style_markdown(chunk)))
    elif kind == "plan":
        steps = [re.sub(r"^\d+\.\s*", "", l) for l in text.split("\n") if l.strip()]
        cells.append(new_markdown_cell(style.plan(arg, steps)))
    elif kind == "fig":
        fig_no += 1
        svg, caption, alt = FIGS[arg]()
        name = f"{fig_no:02d}-{arg.replace('_', '-')}.svg"
        open(os.path.join(svg_dir, name), "w", encoding="utf-8").write(svg)
        url = f"https://raw.githubusercontent.com/vinit-dev-repo/ai-in-one-picture/main/assets/{os.path.basename(os.path.normpath(svg_dir))}/{name}"
        cells.append(new_markdown_cell(style.figure(url, caption, alt)))


for p in parts:
    for line in open(p, encoding="utf-8").read().split("\n"):
        m = re.match(r"#%% (md|code|plan|fig)\s*(.*)$", line.strip())
        if m:
            flush()
            kind, arg, buf = m.group(1), m.group(2).strip(), []
        else:
            buf.append(line)
    flush()
    kind, buf = None, []

nb = new_notebook(cells=cells)
nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
nb.metadata["language_info"] = {"name": "python"}
if "--norun" not in os.environ.get("BUILD_FLAGS", ""):
    NotebookClient(nb, timeout=600, kernel_name="python3").execute()
nbformat.write(nb, out)
n_md = sum(c.cell_type == "markdown" for c in nb.cells)
print(f"wrote {out}: {n_md} markdown cells, {len(nb.cells) - n_md} code cells, {fig_no} figures")
