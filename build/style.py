"""Styling for notebook markdown cells that adapts to the viewer's theme.

Everything is inline `style="..."` on plain HTML, so it survives the HTML sanitizers of GitHub,
Colab, VS Code and JupyterLab. No background or text colour is forced on ordinary text: panels are
transparent and text inherits, so each viewer paints the page in its own light or dark theme.
Tints are semi-transparent greys and the accent colours are mid-tones that read on both.
Markdown inside the HTML is kept after a blank line, so the viewer still parses bold and $math$.
"""
import re

# --- accents: mid-tones, legible on white and on near-black ------------------------------
ORANGE, TEAL, GREEN, GOLD, ROSE, MUTED = "#d9730d", "#0f9d8a", "#2f9e55", "#b07a00", "#d6457a", "#7d8590"
TINT, TINT_STRONG, HAIRLINE = "rgba(128,128,128,0.12)", "rgba(128,128,128,0.18)", "rgba(128,128,128,0.35)"
CALLOUT = "#ffe699"                                   # a fixed pair: yellow strip, black text
FONT = "Nunito,'Segoe UI',Arial,sans-serif"
DISPLAY = "Raleway,'Segoe UI',Arial,sans-serif"

PANEL = f"font-family:{FONT};font-size:15.5px;line-height:1.6;padding:6px 4px 8px 4px;margin:0;"
EYEBROW = "font-size:12px;font-weight:700;letter-spacing:0.09em;text-transform:uppercase;"
CODE = (f"background-color:{TINT_STRONG};font-family:Consolas,'SF Mono',Menlo,monospace;"
        f"font-size:0.92em;padding:1px 5px;border-radius:3px;")


def _code_spans(line):
    """`code` -> an explicitly tinted <code>, so no viewer's own stylesheet decides how it looks."""
    def repl(m):
        body = (m.group(1).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                .replace("$", "&#36;").replace("*", "&#42;").replace("_", "&#95;"))
        return f'<code style="{CODE}">{body}</code>'
    return re.sub(r"`([^`\n]+)`", repl, line)


def _split_row(line):
    cells = re.split(r"(?<!\\)\|", line.strip().strip("|"))
    return [c.strip().replace("\\|", "|") for c in cells]


def _table(lines):
    header, rows = _split_row(lines[0]), [_split_row(l) for l in lines[2:]]
    ncol = len(header)
    out = [f'<table style="border-collapse:collapse;width:100%;margin:10px 0 18px 0;'
           f'font-family:{FONT};font-size:15px;line-height:1.5;">', "<tr>"]
    for h in header:
        out.append(f'<th style="background-color:{TINT_STRONG};text-align:left;font-weight:700;'
                   f'padding:10px 14px;border:0;border-bottom:2px solid {TEAL};white-space:nowrap;">\n\n{h or "&nbsp;"}\n\n</th>')
    out.append("</tr>")
    for row in rows:
        row = (row + [""] * ncol)[:ncol]
        out.append("<tr>")
        for j, cell in enumerate(row):
            plain = re.sub(r"<[^>]+>", "", re.sub(r"\$[^$]*\$", "", cell))
            mathy = "$" in cell and len(plain) <= 26            # a formula cell: never wrap it
            short = len(re.sub(r"<[^>]+>", "", cell)) <= 30 and "<br>" not in cell
            style = (f"background-color:transparent;text-align:left;vertical-align:top;padding:9px 14px;border:0;"
                     f"border-bottom:1px solid {HAIRLINE};")
            style += "font-weight:600;" if j == 0 else "font-weight:400;"
            if mathy or (j == 0 and short):
                style += "white-space:nowrap;"
            out.append(f'<td style="{style}">\n\n{cell or "&nbsp;"}\n\n</td>')
        out.append("</tr>")
    out.append("</table>")
    return "\n".join(out)


def _quote(lines):
    text = " ".join(l[1:].strip() for l in lines).strip()
    m = re.match(r"\*\*Named mistake: (.+?)\*\*\s*(.*)", text)
    if m:
        return (f'<div style="border:1px solid {ROSE};border-left:4px solid {ROSE};border-radius:4px;'
                f'padding:12px 18px 4px 18px;margin:14px 0 18px 0;">\n'
                f'<div style="{EYEBROW}color:{ROSE};">Named mistake</div>\n'
                f'<div style="font-size:18px;font-weight:800;margin:2px 0 4px 0;">{m.group(1).rstrip(".")}</div>\n\n'
                f'{m.group(2)}\n\n</div>')
    m = re.match(r"\*\*(\w+):\*\*\s*(.*)", text)
    if m:   # a stakeholder request: a callout strip
        return (f'<div style="background-color:{CALLOUT};color:#000000;padding:12px 20px 12px 20px;margin:12px 0 18px 0;border-radius:3px;">\n'
                f'<div style="{EYEBROW}color:#5c4a00;">{m.group(1)} asks</div>\n'
                f'<div style="font-size:20px;line-height:1.35;font-weight:400;color:#000000;">{m.group(2)}</div>\n</div>')
    return f'<div style="border-left:3px solid {TEAL};padding:2px 16px;margin:12px 0 16px 0;">\n\n{text}\n\n</div>'


def _heading(line):
    m = re.match(r"# (\d+)\. (.+)", line)
    if m:   # numbered section: a tinted bar with an eyebrow, the lead words in the accent colour
        num, title = m.groups()
        head, sep, rest = title.partition(":")
        return (f'<div style="background-color:{TINT};padding:16px 22px 6px 22px;margin:0 0 16px 0;'
                f'border-left:6px solid {TEAL};">\n'
                f'<div style="{EYEBROW}color:{GOLD};">Section {num}</div>\n\n'
                f'# <span style="color:{ORANGE};font-family:{DISPLAY};">{head}</span>'
                f'<span style="font-family:{DISPLAY};">{sep}{rest}</span>\n\n</div>')
    m = re.match(r"## (\d+\.\d+) (.+)", line)
    if m:
        return (f'## <span style="color:{TEAL};font-family:{DISPLAY};">{m.group(1)}</span> '
                f'<span style="font-family:{DISPLAY};">{m.group(2)}</span>')
    m = re.match(r"(#{2,3}) (.+)", line)
    if m:
        return f'{m.group(1)} <span style="color:{GOLD};font-family:{DISPLAY};">{m.group(2)}</span>'
    return line


def cover(title_lead, title_rest, subtitle, colab_url=None):
    badge = (f'\n\n<a href="{colab_url}" target="_blank"><img src="https://colab.research.google.com/assets/colab-badge.svg" '
             f'alt="Open in Colab"></a>' if colab_url else "")
    return (f'<div style="background-color:{TINT};padding:30px 30px 24px 30px;border-left:6px solid {ORANGE};">\n'
            f'<div style="{EYEBROW}color:{MUTED};">Cheat sheet</div>\n\n'
            f'# <span style="color:{ORANGE};font-family:{DISPLAY};">{title_lead}</span> '
            f'<span style="font-family:{DISPLAY};">{title_rest}</span>\n\n'
            f'<div style="font-size:19px;color:{GOLD};font-family:{FONT};">{subtitle}</div>\n</div>' + badge)


def style_markdown(text):
    """Turn one markdown cell into a styled, theme-neutral panel."""
    lines, out, i = text.split("\n"), [], 0
    fence = False
    for k, raw in enumerate(lines):                       # tint inline code everywhere except inside fenced blocks
        if raw.startswith("```"):
            fence = not fence
        elif not fence:
            lines[k] = _code_spans(raw)
    in_fence = False
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            in_fence = not in_fence
            out.append(line); i += 1; continue
        if in_fence:
            out.append(line); i += 1; continue
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"\|[\s:|-]+\|?\s*$", lines[i + 1]):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            out += ["", _table(lines[i:j]), ""]; i = j; continue
        if line.startswith(">"):
            j = i
            while j < len(lines) and lines[j].startswith(">"):
                j += 1
            out += ["", _quote(lines[i:j]), ""]; i = j; continue
        if line.strip() == "---":
            i += 1; continue
        if line.startswith("#"):
            out += ["", _heading(line), ""]; i += 1; continue
        m = re.match(r"\*\*((In plain words|The story|By hand|The formula|Why |Read the|Experiment|Question the plot answers)[^*]*)\*\*", line)
        if m:
            colour = {"In plain words": GREEN, "The story": GOLD, "By hand": GOLD, "The formula": ORANGE, "Why ": TEAL,
                      "Read the": GOLD, "Experiment": ROSE, "Question the plot answers": GOLD}[m.group(2)]
            line = f'<b style="color:{colour};">{m.group(1)}</b>' + line[m.end():]
        line = line.replace("<details><summary>", f'<details><summary style="color:{TEAL};cursor:pointer;">')
        out.append(line); i += 1
    body = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip("\n")
    body = body.replace("<code>", f'<code style="{CODE}">')        # code written as HTML, e.g. inside <summary>
    return f'<div style="{PANEL}">\n\n{body}\n\n</div>'


def plan(title, steps):
    """Plain-language steps shown before a code cell: numbered badges, one sentence each."""
    rows = []
    for n, step in enumerate(steps, 1):
        step = _code_spans(step)
        badge = (f'<span style="display:inline-block;width:26px;height:26px;border-radius:50%;background-color:{ROSE};'
                 f'color:#ffffff;text-align:center;line-height:26px;font-weight:700;font-size:13px;">{n}</span>')
        rows.append(f'<tr><td style="width:40px;vertical-align:top;padding:7px 4px 0 0;border:0;background-color:transparent;">{badge}</td>'
                    f'<td style="vertical-align:top;padding:7px 0 0 0;border:0;background-color:transparent;text-align:left;">\n\n{step}\n\n</td></tr>')
    return (f'<div style="{PANEL}">\n'
            f'<div style="border:1px solid {ROSE};border-radius:4px;padding:12px 18px 4px 18px;">\n'
            f'<div style="{EYEBROW}color:{ROSE};">The plan, in plain words</div>\n'
            f'<div style="font-size:17px;font-weight:800;margin:2px 0 4px 0;">{title}</div>\n'
            f'<table style="border-collapse:collapse;width:100%;font-family:{FONT};font-size:15px;line-height:1.5;">\n'
            + "\n".join(rows) + "\n</table>\n</div>\n</div>")


def figure(url, caption, alt):
    """A diagram, loaded from the repository. GitHub's notebook viewer removes embedded (data:) images,
    so the picture is referenced by its public address, which GitHub, Colab, VS Code and Jupyter all load.
    The diagram keeps its own dark ground and sits on the page as a framed card."""
    return (f'<div style="{PANEL}">\n'
            f'<img src="{url}" alt="{alt}" width="100%" style="max-width:980px;display:block;border-radius:6px;">\n'
            f'<div style="font-size:13.5px;color:{MUTED};margin-top:6px;">{caption}</div>\n</div>')
