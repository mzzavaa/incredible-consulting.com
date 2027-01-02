#!/usr/bin/env python3
"""Draws the diagrams on the project pages (content/projects/) in the Incredible colours and fonts.

Every diagram is one SVG in assets/slides/, with real text, no screenshot.
Change a diagram here, then run:  python3 tools/build-projects-diagrams.py
The page shows it with the slide shortcode, src="projects-NAME".
No vendor logos, no customer details: see content/projects/_index.md for what is left out.
The drawing helpers are a copy of those in incredible-consulting.org/tools/build-slides.py.
"""
import html, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets/slides"
INK, CARD, HIGH = "#0A0A0B", "#111112", "#1B1A19"
GOLD, WARM, PALE, DEEP = "#B8925A", "#D8B584", "#EBD3AC", "#8C6C3C"
PAPER, MUTE, LINE, GLINE = "#F2EFE9", "#A9A39A", "#34322F", "#6B5638"
SERIF, SANS = "Newsreader, Georgia, serif", "Inter, Helvetica, Arial, sans-serif"
W = 960

def width(s, size, serif=False, weight=400):
    n = sum(.3 if c in " il.,:;'|!jtfI()/·-" else .88 if c in "mwMW@%" else .68 if c.isupper() else .57 for c in s)
    return n * size * (.88 if serif else 1.0) * (1.05 if weight > 400 else 1)

def wrap(s, size, w, serif=False, weight=400):
    lines = []
    for part in s.split("\n"):
        cur = ""
        for word in part.split(" "):
            t = (cur + " " + word).strip()
            if cur and width(t, size, serif, weight) > w: lines.append(cur); cur = word
            else: cur = t
        lines.append(cur)
    return lines

class Slide:
    def __init__(s, name, title=None, eyebrow=None, sub=None, foot=None, h=540):
        s.name, s.h, s.o, s.pad = name, h, [], 0
        y = 50
        if eyebrow: s.t(56, y, eyebrow.upper(), 14, GOLD, weight=500, track=2.2); y += 42
        else: y += 22
        if title: s.t(56, y, title, 36, PAPER, serif=True); y += 32
        if sub:
            for l in wrap(sub, 17, 848): s.t(56, y, l, 17, MUTE); y += 24
        s.y = y
        if foot: s.line([(56, h - 50), (96, h - 50)], GOLD, head=False); s.t(56, h - 24, foot, 14, MUTE)
    def t(s, x, y, txt, size=17, fill=PAPER, anchor="start", serif=False, italic=False, weight=400, track=0):
        a = f'x="{x:g}" y="{y:g}" font-family="{SERIF if serif else SANS}" font-size="{size}" fill="{fill}"'
        if anchor != "start": a += f' text-anchor="{anchor}"'
        if italic: a += ' font-style="italic"'
        a += f' font-weight="{weight}"'
        if track: a += f' letter-spacing="{track}"'
        s.o.append(f"<text {a}>{html.escape(txt, False)}</text>")
    def block(s, x, y, txt, size, fill, w, lh=1.4, **k):
        for l in wrap(txt, size, w, k.get("serif", False), k.get("weight", 400)): s.t(x, y, l, size, fill, **k); y += size * lh
        return y
    def rect(s, x, y, w, h, fill=CARD, stroke=LINE, r=4, dash=False, sw=1.2):
        s.o.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"' + (' stroke-dasharray="6 5"' if dash else "") + "/>")
    def circle(s, x, y, r, fill=CARD, stroke=GOLD, sw=1.5): s.o.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def path(s, d, stroke=GOLD, fill="none", sw=2): s.o.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
    def line(s, pts, stroke=GOLD, head=True, both=False, dash=False, sw=1.5):
        s.o.append('<polyline points="' + " ".join(f"{x:g},{y:g}" for x, y in pts) + f'" fill="none" stroke="{stroke}" stroke-width="{sw}"' + (' stroke-dasharray="5 5"' if dash else "") + "/>")
        def tip(a, b):
            dx, dy = b[0]-a[0], b[1]-a[1]; n = (dx*dx+dy*dy)**.5; dx /= n; dy /= n
            p = [(b[0], b[1]), (b[0]-9*dx-4.5*dy, b[1]-9*dy+4.5*dx), (b[0]-9*dx+4.5*dy, b[1]-9*dy-4.5*dx)]
            s.o.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{stroke}"/>')
        if head: tip(pts[-2], pts[-1])
        if both: tip(pts[1], pts[0])
    def node(s, cx, cy, title, sub=None, w=140, h=56, size=15, accent=False, outside=False, subsize=14):
        s.rect(cx-w/2, cy-h/2, w, h, HIGH if accent else INK if outside else CARD, GOLD if accent else LINE if outside else GLINE)
        ls = [(l, size, PAPER, 500) for l in wrap(title, size, w-14, weight=500)] + ([(l, subsize, MUTE, 400) for l in wrap(sub, subsize, w-14)] if sub else [])
        step = 18 if size >= 15 else 16; y = cy - step*(len(ls)-1)/2 + size*.35
        for l, z, f, wt in ls: s.t(cx, y, l, z, f, "middle", weight=wt); y += step
    def save(s):
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / f"{s.name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-s.pad} 0 {W+2*s.pad} {s.h}">\n<rect x="{-s.pad}" width="{W+2*s.pad}" height="{s.h}" fill="{INK}"/>\n' + "\n".join(s.o) + "\n</svg>\n")

# ---------------------------------------------------------------- One pipeline
s = Slide("projects-pipeline", "One pipeline, four customers", eyebrow="What stayed the same", h=660)
y = 212
s.node(116, y, "Amazon S3", "upload starts it", w=120, h=84)
s.node(276, y, "MediaConvert", "smaller copy, sound, frames", w=150, h=96)
s.node(456, y-52, "Transcribe", "what is said", w=150, h=70)
s.node(456, y+52, "Rekognition", "what is shown", w=150, h=70)
s.node(640, y, "Bedrock", "summary, metadata, rules", w=160, h=96, accent=True)
s.node(826, y, "MediaConvert", "the finished videos", w=156, h=84)
s.line([(176, y), (201, y)])
for d in (-52, 52): s.line([(351, y), (366, y), (366, y+d), (381, y+d)]); s.line([(531, y+d), (545, y+d), (545, y), (560, y)])
s.line([(720, y), (748, y)])
s.rect(56, 322, 848, 42, INK, GLINE); s.t(480, 349, "AWS Step Functions runs the steps in order and shows where one failed", 16, WARM, "middle")
s.t(56, 412, "WHAT CHANGED", 14, GOLD, weight=500, track=2.2)
for i, (hd, tx) in enumerate([("News", "Journalistic checks, and who is responsible for what"), ("Races", "Several cameras at once, and minutes to deliver"), ("Broadcasting", "A quality threshold, and workflows that already exist"), ("Event videos", "Templates for the cut, formats for social media")]):
    x = 56 + i*217; s.rect(x, 432, 197, 156); s.rect(x, 432, 197, 3, GOLD, GOLD, 0); s.t(x+18, 472, hd, 22, PAPER, serif=True); s.block(x+18, 504, tx, 16, MUTE, 165)
s.save()

# ---------------------------------------------------------------- News
s = Slide("projects-news-scope", "From four ideas to one", eyebrow="How the scope got smaller", h=560)
cols = [(56, "Workshop 1"), (364, "Three weeks in between"), (672, "Workshop 2")]
for x, t in cols: s.t(x, 158, t, 22, PAPER, serif=True)
for i, t in enumerate(["Field reports", "Second kind of video", "Third kind of video", "Fourth kind of video"]):
    yy = 206 + i*72; s.node(162, yy, t, w=212, h=54, size=17, accent=not i, outside=bool(i))
for i, (t, u) in enumerate([("Reporters were asked", "One said it would change their work"), ("The technology was checked", "All four at once: none done well"), ("Somebody said no to extras", "No archive, no second source")]):
    yy = 222 + i*88; s.node(480, yy, t, u, w=250, h=74, size=16)
s.line([(268, 206), (318, 206), (318, 310), (355, 310)])
for i in (1, 2, 3): s.line([(268, 206+i*72), (318, 206+i*72)], GLINE, head=False)
s.line([(318, 206), (318, 422)], GLINE, head=False)
s.line([(605, 310), (672, 310)])
s.rect(672, 185, 232, 250, HIGH, GOLD); s.t(692, 220, "Field reports", 19, PAPER, weight=500)
yy = 252
for t in ["Filmed on a smartphone", "One user at a time", "Strong checks on the result", "Tested with real footage"]: s.line([(692, yy-5), (704, yy-5)], GOLD, head=False); yy = s.block(714, yy, t, 16, PALE, 180) + 8
s.line([(56, 474), (904, 474)], LINE, head=False)
s.block(56, 506, "Workshop 3 was about how to run it responsibly, no longer about whether the idea was real.", 17, MUTE, 848)
s.save()

# ---------------------------------------------------------------- Races
s = Slide("projects-races-flow", "From several cameras to one video", eyebrow="Highlights from races", h=500)
for i in range(3): s.node(122, 184+i*76, "Fixed camera", w=132, h=54, outside=True)
s.node(316, 260, "Synchronise", "the same moment in every picture", w=160, h=116)
s.node(514, 260, "Detect and track", "which athlete is where", w=160, h=116)
s.node(706, 260, "Edit", "choose and cut, automatically", w=150, h=116, accent=True)
s.node(858, 260, "Highlight", w=92, h=54, size=15)
for i in range(3): s.line([(188, 184+i*76), (212, 184+i*76), (212, 260), (236, 260)], head=i == 1)
s.line([(396, 260), (434, 260)]); s.line([(594, 260), (631, 260)]); s.line([(781, 260), (812, 260)])
s.line([(56, 396), (904, 396)], GOLD, head=True); s.circle(56, 396, 5, GOLD); s.t(56, 428, "Filmed", 16, MUTE); s.t(904, 428, "Delivered", 16, MUTE, "end"); s.t(480, 428, "The limit: delivery within minutes", 17, WARM, "middle")
s.save()

# ---------------------------------------------------------------- Broadcasting
s = Slide("projects-broadcast-quality", "Before, after and the target", eyebrow="Quality of the transcripts", h=470)
x0, full = 300, 560
for i, (t, u, v, lab, c) in enumerate([("Before", "the existing transcripts", 80, "80%", GLINE), ("Uplift", "named in the article", 95, "95%", DEEP), ("Target", "set at the start", 97, "97% or more", GOLD)]):
    yy = 150 + i*84; s.t(56, yy+22, t, 20, PAPER, weight=500); s.t(56, yy+46, u, 15, MUTE)
    s.rect(x0, yy, full, 50, INK, LINE, 2); s.rect(x0, yy, full*v/100, 50, c, c, 2); s.t(x0+16, yy+32, lab, 20, INK if c == GOLD else PAPER, weight=500)
s.t(x0, 410, "0", 14, MUTE); s.t(x0+full, 410, "100%", 14, MUTE, "end")
s.t(56, 446, "How the percentages were measured is not public.", 15, MUTE)
s.save()

# ---------------------------------------------------------------- Construction files
s = Slide("projects-files-boundary", "Names stay, text goes", eyebrow="Old construction files", h=612)
s.rect(56, 128, 560, 354, INK, GOLD, 6, dash=True); s.t(76, 158, "In the building", 16, WARM, weight=500)
s.rect(692, 128, 212, 354, INK, GLINE, 6); s.t(712, 158, "Outside", 16, WARM, weight=500)
s.node(146, 230, "Scan", "paper and large drawings", w=150, h=88)
s.node(330, 230, "Read the text", "text recognition", w=150, h=88)
s.node(514, 230, "Replace names", "by placeholders", w=150, h=88, accent=True)
s.node(798, 230, "Process", "only text without names", w=176, h=88)
s.node(514, 388, "The key", "placeholder to real name", w=150, h=88, outside=True)
s.node(238, 388, "Searchable file", "type, date, case number", w=220, h=88)
s.line([(221, 230), (255, 230)]); s.line([(405, 230), (439, 230)]); s.line([(589, 230), (710, 230)]); s.line([(514, 274), (514, 344)])
s.line([(798, 274), (798, 458), (238, 458), (238, 432)]); s.line([(439, 388), (348, 388)], WARM, dash=True)
s.t(56, 522, "Solid line: the way of a file. Dashed line: real values can be put back, as an option.", 16, MUTE)
s.t(56, 550, "Measured in one run: every file passed the automatic check before release.", 16, PAPER)
s.t(56, 578, "Not checked yet: the same by a person, and on drawings.", 16, PAPER)
s.save()
