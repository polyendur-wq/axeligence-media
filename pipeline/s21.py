"""short-21: 3 things to know after a failed polygraph (3 THINGS TO KNOW, 2nd; two-clashing-quotes opening, like short-17)."""
import math
from PIL import Image, ImageDraw
from sam5 import *
from s15 import table_scene, speech, chip
from s17 import ill, intro, cta, form, two_people

VOICE = "v21.raw"; TOTAL = 38.8  # voice 37.28 s + 1.5 s hold (11 Dec: end audio was clipped on platforms)
DARK = (22, 33, 58)

def fade_in(S, lay, u):
    lay = lay.crop((0, 0, W, 1260)); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * ease(u)))); S.alpha_composite(lay)

def envelope(d, x0, y0, x1, y1, col=(248, 250, 252), flap=(226, 232, 240)):
    d.rounded_rectangle((x0, y0, x1, y1), radius=18, fill=col, outline=(148, 163, 184), width=5)
    d.polygon([(x0 + 6, y0 + 6), ((x0 + x1) / 2, (y0 + y1) / 2 + 20), (x1 - 6, y0 + 6)], fill=flap, outline=(148, 163, 184))

# ---------- scenes ----------
def quotes(S, t, lt):
    two_people(S, t, lt, ["\"Failed the polygraph?", "It's over.\""], ["\"No way,", "just appeal it.\""], 0.0, 2.4)

def everyone(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(30, 41, 59))
    msgs = [("\"It's over.\"", 120, 140, 0.0), ("\"Appeal it!\"", 520, 330, 0.25), ("\"Just wait.\"", 160, 520, 0.5), ("\"Retake it.\"", 540, 700, 0.75), ("\"Forget that job.\"", 110, 880, 1.0)]
    for txt, x, y, t0 in msgs:
        u = (lt - t0) / 0.25
        if u <= 0: continue
        lay = layer(); g = ImageDraw.Draw(lay); f = F("ExtraBold", 54); w = f.getlength(txt) + 70; dy = 20 * (1 - ease(u))
        g.rounded_rectangle((x, y + dy, x + w, y + 120 + dy), radius=40, fill=(248, 250, 252, 255))
        g.text((x + 35, y + 30 + dy), txt, font=f, fill=INK)
        fade_in(S, lay, u)
    d = ImageDraw.Draw(S)
    if lt > 1.4: d.text((W / 2, 1110), "?", font=F("ExtraBold", 150), fill=AMBER, anchor="mm")

def title3(img, t, lt):
    sam_close(img, t, lt, expr="confident")
    pill(img, W / 2, 300, "3 THINGS TO KNOW", bg=BLUE, size=64, u=lt / 0.35)
    pill(img, W / 2, 440, "after a failed polygraph", bg=WHITE, fg=INK, size=50, u=(lt - 1.0) / 0.3)

def in_writing(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(226, 232, 240))
    chip(S, 60, 90, "1", "Ask in writing", lt / 0.3)
    form(d, 170, 260, 910, 1000, "Your result")
    lines = [("Result:", 0.6), ("Reasons:", 1.4)]
    for k, (lab, t0) in enumerate(lines):
        y = 420 + k * 220
        d.text((240, y), lab, font=F("ExtraBold", 50), fill=INK)
        u = ease((lt - t0) / 0.8)
        if u > 0: d.rounded_rectangle((240, y + 80, 240 + 600 * u, y + 108), radius=10, fill=(30, 58, 138))
    u = (lt - 2.4) / 0.4
    if u > 0:
        lay = layer(); g = ImageDraw.Draw(lay); dy = 40 * (1 - ease(u))
        envelope(g, 120, 1020 + dy, 500, 1230 + dy)
        fade_in(S, lay, u)

def options(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    chip(S, 60, 90, "2", "Ask what's possible", lt / 0.3)
    for k, (txt, t0) in enumerate([("A review?", 0.9), ("An appeal?", 1.6), ("A retest?", 2.4)]):
        card(S, (90, 260 + k * 170, 640, 400 + k * 170), txt, None, u=(lt - t0) / 0.3, title_size=54)
    # calendar with the deadline circled
    u = (lt - 3.2) / 0.35
    if u > 0:
        lay = layer(); g = ImageDraw.Draw(lay)
        g.rounded_rectangle((660, 300, 1000, 680), radius=24, fill=(248, 250, 252, 255))
        g.rounded_rectangle((660, 300, 1000, 380), radius=24, fill=RED + (255,)); g.rectangle((660, 350, 1000, 380), fill=RED + (255,))
        for r in range(3):
            for c in range(4): g.rounded_rectangle((690 + c * 75, 410 + r * 85, 745 + c * 75, 470 + r * 85), radius=8, fill=(226, 232, 240, 255))
        g.ellipse((820, 555, 920, 655), outline=RED + (255,), width=10)
        fade_in(S, lay, u)
    pill(S, 830, 760, "DEADLINE?", bg=AMBER, fg=INK, size=48, u=(lt - 3.6) / 0.3)

def own_rules(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    for k, (name, col, t0) in enumerate([("Agency", AMBER, 0.0), ("Employer", (148, 163, 184), 0.4), ("Agency", (96, 165, 250), 0.8)]):
        u = (lt - t0) / 0.3
        if u <= 0: continue
        x = 70 + k * 330
        lay = layer(); g = ImageDraw.Draw(lay); dy = 30 * (1 - ease(u))
        g.rounded_rectangle((x, 220 + dy, x + 280, 640 + dy), radius=20, fill=(30, 58, 138, 255))
        g.rectangle((x + 20, 220 + dy, x + 50, 640 + dy), fill=(23, 37, 84, 255))
        g.ellipse((x + 110, 290 + dy, x + 210, 390 + dy), fill=col + (255,))
        g.text((x + 160, 450 + dy), name, font=F("ExtraBold", 42), fill=WHITE, anchor="ma")
        g.text((x + 160, 520 + dy), "rules", font=F("SemiBold", 36), fill=LIGHT, anchor="ma")
        fade_in(S, lay, u)
    card(S, (90, 760, 990, 960), "Each one has", "its own rules", u=(lt - 1.2) / 0.35, title_size=54)

def notebook(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(226, 232, 240))
    chip(S, 60, 90, "3", "Write it down today", lt / 0.3)
    d.rounded_rectangle((180, 250, 900, 1120), radius=24, fill=(254, 252, 232), outline=(202, 138, 4), width=6)
    for k in range(10): d.ellipse((150, 300 + k * 80, 210, 340 + k * 80), outline=(100, 116, 139), width=6)
    d.text((260, 290), "The exam, today:", font=F("ExtraBold", 50), fill=INK)
    for k in range(6):
        u = ease((lt - 0.5 - k * 0.45) / 0.45)
        if u > 0: d.line([(260, 420 + k * 95), (260 + (560 - 90 * (k % 2)) * u, 420 + k * 95)], fill=(30, 58, 138), width=8)
    # small clock: "today"
    clock(d, 960, 390, 62, 6, 30)

def no_guarantee(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    d.rounded_rectangle((200, 280, 880, 900), radius=24, fill=(248, 250, 252))
    for k in range(6): d.rounded_rectangle((260, 360 + k * 80, 820, 384 + k * 80), radius=8, fill=(203, 213, 225))
    stamp(S, "NO GUARANTEE", 540, 600, RED, (lt - 0.3) / 0.4, ang=-8, size=70)
    card(S, (60, 1000, 740, 1170), "of a different result", None, u=(lt - 0.2) / 0.35, title_size=52)

def calm_vs_angry(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(203, 213, 225))
    for k, (x, ok, lab, t0) in enumerate([(80, True, "Calm, written", 0.2), (580, False, "Angry", 1.4)]):
        u = (lt - t0) / 0.35
        if u <= 0: continue
        lay = layer(); g = ImageDraw.Draw(lay); dy = 30 * (1 - ease(u))
        g.rounded_rectangle((x, 220 + dy, x + 420, 820 + dy), radius=22, fill=(248, 250, 252, 255), outline=(148, 163, 184, 255), width=5)
        for j in range(6):
            if ok: g.rounded_rectangle((x + 40, 300 + j * 75 + dy, x + 380, 320 + j * 75 + dy), radius=8, fill=(148, 163, 184, 255))
            else: g.line([(x + 40 + 30 * (j % 2), 300 + j * 75 + dy), (x + 380, 330 + j * 75 + dy)], fill=RED + (255,), width=10)
        badge(g, x + 210, 760 + dy, ok, r=50)
        g.text((x + 210, 860 + dy), lab, font=F("ExtraBold", 50), fill=INK, anchor="ma")
        fade_in(S, lay, u)
    pill(S, 400, 1060, "FAR STRONGER", bg=GREEN, size=60, u=(lt - 2.6) / 0.3)

SCENES = [
    (0.0, 4.4, ill(quotes, "surprised")),
    (4.4, 6.5, ill(everyone, "think")),
    (6.5, 9.15, intro),
    (9.15, 12.3, title3),
    (12.3, 16.5, ill(in_writing, "talk")),
    (16.5, 21.3, ill(options, "think")),
    (21.3, 24.4, ill(own_rules, "serious")),
    (24.4, 29.15, ill(notebook, "warm")),
    (29.15, 31.2, ill(no_guarantee, "concerned")),
    (31.2, 35.25, ill(calm_vs_angry, "confident")),
    (35.25, TOTAL, cta),
]
CAPS = [
    (0.0, 2.4, "\"Failed the polygraph? It's over.\""),
    (2.4, 4.4, "\"No way, just appeal it.\""),
    (4.4, 6.5, "Everyone tells you something different."),
    (6.5, 9.15, "Hi, I'm Sam, your polygraph guide."),
    (9.15, 12.3, "Here are three things to know after a failed polygraph."),
    (12.3, 16.5, "One: ask for the result, and the reasons, in writing."),
    (16.5, 20.4, "Two: ask if there's a review, an appeal or a retest,"),
    (20.4, 21.3, "and the deadline."),
    (21.3, 24.4, "Every agency and employer has its own rules."),
    (24.4, 27.7, "Three: today, write down what happened in the exam,"),
    (27.7, 29.15, "while you still remember it."),
    (29.15, 31.2, "Nothing guarantees a different result."),
    (31.2, 35.25, "But a calm, written request is far stronger than an angry one."),
    (35.25, TOTAL, "Want the full guide? Link in bio."),
]
