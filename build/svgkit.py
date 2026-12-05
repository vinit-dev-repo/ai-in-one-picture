"""Tiny SVG drawing kit in the OopsToAha diagram style: flat fills, solid lines, square corners,
sand connectors, round rose step badges. Text is real text, so it stays sharp and searchable."""
from html import escape

BG, INK, SOFT, MUTED, RULE = "#262626", "#ffffff", "#efefef", "#9e9e9e", "#434343"
SAND, ROSE, TEAL = "#f7d794", "#c44569", "#00a4a6"
FONT = "Nunito, 'Segoe UI', Arial, sans-serif"
KINDS = {  # name: (fill, stroke) - soothing flat tints on the dark ground
    "blue": ("#27323d", "#5b8db8"), "teal": ("#21383a", "#00a4a6"), "sand": ("#3a3424", "#f7d794"),
    "rose": ("#3c2931", "#c44569"), "violet": ("#302a45", "#8c4fff"), "slate": ("#2f3338", "#7d8998"),
    "green": ("#25382b", "#78e08f"), "orange": ("#3d2f22", "#e67e22"),
}


class Svg:
    def __init__(self, w, h, title, desc):
        self.w, self.h, self.parts = w, h, []
        self.head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
                     f'role="img" font-family="{FONT}"><title>{escape(title)}</title><desc>{escape(desc)}</desc>'
                     f'<defs><marker id="ah" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" '
                     f'orient="auto-start-reverse"><path d="M1 1.5 L9 5 L1 8.5 L3 5 z" fill="{SAND}"/></marker></defs>'
                     f'<rect width="{w}" height="{h}" fill="{BG}"/>')
        self.text(24, 32, title, size=18, weight=600, fill=INK)
        self.line(24, 44, w - 24, 44, stroke=RULE, sw=0.8)

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=13, weight=400, fill=SOFT, anchor="start", italic=False):
        style = ' font-style="italic"' if italic else ""
        self.add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
                 f'text-anchor="{anchor}"{style}>{escape(s)}</text>')

    def rect(self, x, y, w, h, fill, stroke, sw=0.9, rx=4):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def box(self, x, y, w, h, title, lines=(), kind="blue", center=False):
        fill, stroke = KINDS[kind]
        self.rect(x, y, w, h, fill, stroke)
        tx, anchor = (x + w / 2, "middle") if center else (x + 16, "start")
        ty = y + h / 2 + 5 if (center and not lines) else y + 26     # a lone centred title sits mid-box
        self.text(tx, ty, title, size=14.5, weight=600, fill=INK, anchor=anchor)
        for k, line in enumerate(lines):
            self.text(tx, y + 47 + 18.5 * k, line, size=12.5, fill="#d6d6d6", anchor=anchor)

    def group(self, x, y, w, h, label):
        self.rect(x, y, w, h, "none", "#5d6670", sw=0.8)
        self.text(x + 14, y + 20, label, size=11.5, weight=600, fill=MUTED)

    def note(self, x, y, w, h, title, lines):
        self.rect(x, y, w, h, "#ffe699", "#ffe699", rx=0)
        self.text(x + 16, y + 22, title, size=12.5, weight=700, fill="#000000")
        for k, line in enumerate(lines):
            self.text(x + 16, y + 41 + 18 * k, line, size=12.5, fill="#1a1a1a")

    def arrow(self, pts, label=None, badge=None, label_at=None, head=True, curve=None):
        """Connectors only ever run horizontally or vertically. A slanted two-point link is re-routed as an
        elbow (down, across, down - or across, down, across), and every elbow gets a rounded corner."""
        if len(pts) == 2 and pts[0][0] != pts[1][0] and pts[0][1] != pts[1][1]:
            (x1, y1), (x2, y2) = pts
            if curve == "v" or (curve is None and abs(y2 - y1) >= 0.25 * abs(x2 - x1)):
                ym = (y1 + y2) / 2
                pts = [(x1, y1), (x1, ym), (x2, ym), (x2, y2)]
            else:
                xm = (x1 + x2) / 2
                pts = [(x1, y1), (xm, y1), (xm, y2), (x2, y2)]
        if len(pts) == 2:
            d = f"M{pts[0][0]} {pts[0][1]} L{pts[1][0]} {pts[1][1]}"
        else:
            d = f"M{pts[0][0]} {pts[0][1]}"
            for (ax, ay), (bx, by), (cx, cy) in zip(pts, pts[1:], pts[2:]):
                r = min(10, (abs(bx - ax) + abs(by - ay)) / 2, (abs(cx - bx) + abs(cy - by)) / 2)
                ux, uy = (bx - ax) and (bx - ax) / abs(bx - ax), (by - ay) and (by - ay) / abs(by - ay)
                vx, vy = (cx - bx) and (cx - bx) / abs(cx - bx), (cy - by) and (cy - by) / abs(cy - by)
                d += f" L{bx - ux * r} {by - uy * r} Q{bx} {by} {bx + vx * r} {by + vy * r}"
            d += f" L{pts[-1][0]} {pts[-1][1]}"
        end = ' marker-end="url(#ah)"' if head else ""
        self.add(f'<path d="{d}" fill="none" stroke="{SAND}" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"{end}/>')
        if label or badge:
            if len(pts) == 2:
                (x1, y1), (x2, y2) = pts
            else:                                   # label the longest straight run
                (x1, y1), (x2, y2) = max(zip(pts, pts[1:]), key=lambda seg: abs(seg[0][0] - seg[1][0]) + abs(seg[0][1] - seg[1][1]))
            mx, my = label_at or ((x1 + x2) / 2, (y1 + y2) / 2)
            if label:
                self.text(mx, my - 8, label, size=11.5, fill=MUTED, anchor="middle")
            if badge:
                by = my + 15 if label else my
                self.badge(mx, by, badge)

    def hop(self, p1, p2, lift=26):
        """A small arc from one point to the next, like a ball bouncing downhill."""
        (x1, y1), (x2, y2) = p1, p2
        self.add(f'<path d="M{x1:.1f} {y1:.1f} Q{(x1 + x2) / 2:.1f} {min(y1, y2) - lift:.1f} {x2:.1f} {y2:.1f}" fill="none" '
                 f'stroke="{SAND}" stroke-width="1.1" stroke-linecap="round" marker-end="url(#ah)"/>')

    def badge(self, x, y, n):
        self.add(f'<circle cx="{x}" cy="{y}" r="9.5" fill="{ROSE}" stroke="{BG}" stroke-width="2"/>')
        self.text(x, y + 3.8, str(n), size=11, weight=700, fill=INK, anchor="middle")

    def line(self, x1, y1, x2, y2, stroke=RULE, sw=1):
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"/>')

    def path(self, pts, stroke, sw=1.8, fill="none"):
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')

    def dot(self, x, y, r=5, fill=INK, stroke=BG):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')

    def circle(self, cx, cy, r, stroke, fill=None, op=0.22, sw=1.1):
        f = f'fill="{fill}" fill-opacity="{op}"' if fill else 'fill="none"'
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" {f} stroke="{stroke}" stroke-width="{sw}"/>')

    def lens(self, cx1, cx2, cy, r, fill, op=0.55):
        """The overlap of two equal circles that sit side by side."""
        xm = (cx1 + cx2) / 2
        dy = (r * r - ((cx2 - cx1) / 2) ** 2) ** 0.5
        self.add(f'<path d="M{xm} {cy - dy:.1f} A{r} {r} 0 0 1 {xm} {cy + dy:.1f} A{r} {r} 0 0 1 {xm} {cy - dy:.1f} Z" fill="{fill}" fill-opacity="{op}"/>')

    def render(self):
        return self.head + "".join(self.parts) + "</svg>"
