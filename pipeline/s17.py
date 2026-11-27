"""short-17: 3 things to know before a police polygraph ("3 THINGS TO KNOW" format).
First spec with per-scene expressions (25 Nov rule): every scene names Sam's expression;
blinks, head tilt/nod/shake and the talking mouth come from sam5."""
import math
from PIL import Image, ImageDraw
from sam5 import *
from s15 import table_scene, speech, chip

VOICE = "v17.raw"; TOTAL = 36.0

# ---------- shared helpers (also used by s18) ----------
def ill(fn, expr="talk"):
    """Full-screen illustration + Sam inset with this scene's expression."""
    def f(img, t, lt):
        frame_box(img, fn, t, lt)
        sam_inset(img, t, expr, lt)
    return f

def intro(img, t, lt):
    def top(img, t, lt):
        card(img, (160, 360, 920, 600), "Sam", "your polygraph guide", u=(lt - 0.3) / 0.4, color=BLUE, tcol=WHITE, title_size=80)
    sam_desk(img, t, lt, expr="warm", wave=lt < 2.0, top=top)

def cta(img, t, lt):
    def top(img, t, lt):
        card(img, (110, 340, 970, 600), "Want the full guide?", "Link in bio", u=lt / 0.4, title_size=60)
    sam_desk(img, t, lt, expr="smile", top=top)

def two_people(S, t, lt, left_lines, right_lines, t_left=0.0, t_right=1.4, wall=(219, 234, 254)):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=wall)
    d.rectangle((0, 980, W, 1260), fill=(148, 163, 184))
    person(d, 270, 700, 1.05, shirt=(22, 163, 74), skin=(222, 178, 140), hair=(40, 30, 25))
    person(d, 810, 700, 1.05, shirt=(220, 38, 38), skin=(200, 150, 115), hair=(25, 25, 30))
    if lt > t_left: speech(S, (40, 150, 600, 420), left_lines, (lt - t_left) / 0.3, tail=(260, 560))
    if lt > t_right: speech(S, (480, 380, 1040, 640), right_lines, (lt - t_right) / 0.3, tail=(820, 600))

def form(d, x0, y0, x1, y1, title):
    d.rounded_rectangle((x0, y0, x1, y1), radius=26, fill=(248, 250, 252), outline=(148, 163, 184), width=6)
    d.rounded_rectangle(((x0 + x1) / 2 - 90, y0 - 30, (x0 + x1) / 2 + 90, y0 + 30), radius=14, fill=(100, 116, 139))
    d.text(((x0 + x1) / 2, y0 + 70), title, font=F("ExtraBold", 50), fill=INK, anchor="ma")

def police_badge(d, cx, cy, r, col=AMBER):
    pts = []
    for k in range(14):
        a = k / 14 * 2 * math.pi - math.pi / 2; rr = r if k % 2 == 0 else r * 0.78
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col); d.ellipse((cx - r * .5, cy - r * .5, cx + r * .5, cy + r * .5), fill=(30, 58, 138))
    d.ellipse((cx - r * .2, cy - r * .2, cx + r * .2, cy + r * .2), fill=col)

# ---------- short-17 scenes ----------
def quotes(S, t, lt):
    two_people(S, t, lt, ["\"The police", "polygraph? Easy.\""], ["\"No way,", "it's brutal.\""], 0.0, 1.45)

def everyone(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(30, 41, 59))
    msgs = [("\"Just relax!\"", 120, 140, 0.0), ("\"It's a trick.\"", 520, 330, 0.3), ("\"Easy.\"", 160, 520, 0.6), ("\"Brutal.\"", 560, 700, 0.9), ("\"Nobody passes!\"", 120, 880, 1.2)]
    for txt, x, y, t0 in msgs:
        u = (lt - t0) / 0.25
        if u <= 0: continue
        lay = layer(); g = ImageDraw.Draw(lay); f = F("ExtraBold", 54); w = f.getlength(txt) + 70; dy = 20 * (1 - ease(u))
        g.rounded_rectangle((x, y + dy, x + w, y + 120 + dy), radius=40, fill=(248, 250, 252, 255))
        g.text((x + 35, y + 30 + dy), txt, font=f, fill=INK)
        lay = lay.crop((0, 0, W, 1260)); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * ease(u)))); S.alpha_composite(lay)
    d = ImageDraw.Draw(S)
    if lt > 1.4: d.text((W / 2, 1110), "?", font=F("ExtraBold", 150), fill=AMBER, anchor="mm")

def title3(img, t, lt):
    sam_close(img, t, lt, expr="confident")
    pill(img, W / 2, 300, "3 THINGS TO KNOW", bg=BLUE, size=64, u=lt / 0.35)
    pill(img, W / 2, 440, "before a police polygraph", bg=WHITE, fg=INK, size=50, u=(lt - 0.9) / 0.3)

def application(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(226, 232, 240))
    form(d, 150, 260, 930, 1180, "Your application")
    police_badge(d, 830, 370, 62)
    for k in range(6): d.rounded_rectangle((220, 420 + k * 105, 860, 446 + k * 105), radius=10, fill=(203, 213, 225))
    chip(S, 60, 90, "1", "Questions follow it", lt / 0.3)

def items(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(226, 232, 240))
    form(d, 150, 140, 930, 1180, "Personal history")
    for k, (txt, t0) in enumerate([("Drug use", 0.15), ("Crimes", 0.75), ("Work history", 1.35)]):
        u = (lt - t0) / 0.3
        if u <= 0: continue
        card(S, (210, 300 + k * 170, 870, 440 + k * 170), txt, None, u=u, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=52)
    if lt > 2.6:
        card(S, (110, 880, 970, 1080), "What you already", "wrote down", u=(lt - 2.6) / 0.35, title_size=52)

def reviewed(S, t, lt):
    table_scene(S, t, lt, sheet=True)
    chip(S, 60, 150, "2", "Every question, first", lt / 0.3)
    for k, t0 in enumerate((1.0, 1.6, 2.2)):
        u = (lt - t0) / 0.3
        if u > 0: card(S, (60, 300 + k * 140, 560, 420 + k * 140), f"Question {k + 1}", None, u=u, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=44)
    card(S, (560, 980, 1020, 1150), "Before the", "sensors go on", u=(lt - 2.8) / 0.35, title_size=46)

def ask_word(S, t, lt):
    table_scene(S, t, lt, cand_bubble=["\"What do you mean", "by 'regularly'?\""], cand_t=0.1)
    pill(S, 400, 1000, "ASK ABOUT ANY WORD", bg=GREEN, size=50, u=(lt - 0.7) / 0.3)

def admission(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(22, 33, 58))
    chip(S, 60, 100, "3", "Not every admission", lt / 0.3)
    # a file with two stamps: amber "REVIEW" vs not an automatic red "OUT"
    d.rounded_rectangle((200, 300, 880, 1000), radius=24, fill=(248, 250, 252))
    for k in range(7): d.rounded_rectangle((260, 380 + k * 70, 820, 400 + k * 70), radius=8, fill=(203, 213, 225))
    stamp(S, "NOT AUTOMATIC", 540, 700, RED, (lt - 0.9) / 0.4, ang=-8, size=52)
    card(S, (90, 1040, 990, 1190), "disqualifies you", None, u=(lt - 0.4) / 0.35, title_size=54)

def departments(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(22, 33, 58))
    for k, (name, col, t0) in enumerate([("Dept A", AMBER, 0.0), ("Dept B", (148, 163, 184), 0.4), ("Dept C", (96, 165, 250), 0.8)]):
        u = (lt - t0) / 0.3
        if u <= 0: continue
        x = 70 + k * 330
        lay = layer(); g = ImageDraw.Draw(lay); dy = 30 * (1 - ease(u))
        g.rounded_rectangle((x, 220 + dy, x + 280, 640 + dy), radius=20, fill=(30, 58, 138, 255))
        g.rectangle((x + 20, 220 + dy, x + 50, 640 + dy), fill=(23, 37, 84, 255))
        police_badge(g, x + 160, 340 + dy, 60, col)
        g.text((x + 160, 450 + dy), name, font=F("ExtraBold", 44), fill=WHITE, anchor="ma")
        g.text((x + 160, 520 + dy), "rules", font=F("SemiBold", 36), fill=LIGHT, anchor="ma")
        lay = lay.crop((0, 0, W, 1260)); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * ease(u)))); S.alpha_composite(lay)
    card(S, (90, 760, 990, 960), "Each department", "sets its own rules", u=(lt - 1.2) / 0.35, title_size=54)
    pill(S, 400, 1020, "READ YOURS", bg=GREEN, size=54, u=(lt - 2.0) / 0.3)

SCENES = [
    (0.0, 4.3, ill(quotes, "surprised")),
    (4.3, 6.6, ill(everyone, "think")),
    (6.6, 9.1, intro),
    (9.1, 12.6, title3),
    (12.6, 15.9, ill(application, "talk")),
    (15.9, 20.1, ill(items, "warm")),
    (20.1, 24.7, ill(reviewed, "talk")),
    (24.7, 27.0, ill(ask_word, "confident")),
    (27.0, 30.1, ill(admission, "concerned")),
    (30.1, 33.3, ill(departments, "serious")),
    (33.3, TOTAL, cta),
]
CAPS = [
    (0.0, 1.4, "\"The police polygraph? Easy.\""),
    (1.4, 4.3, "\"No way, it's brutal.\""),
    (4.3, 6.6, "Everyone tells you something different."),
    (6.6, 9.1, "Hi, I'm Sam, your polygraph guide."),
    (9.1, 12.6, "Here are three things to know before a police polygraph."),
    (12.6, 15.9, "One: the questions usually follow your application."),
    (15.9, 18.5, "Drug use, crimes, work history..."),
    (18.5, 20.1, "what you already wrote down."),
    (20.1, 24.7, "Two: the examiner goes over every question with you before the sensors go on."),
    (24.7, 27.0, "Ask about any word that isn't clear."),
    (27.0, 30.1, "Three: not every admission disqualifies you."),
    (30.1, 33.3, "Each department sets its own rules, so read yours."),
    (33.3, TOTAL, "Want the full guide? Link in bio."),
]
