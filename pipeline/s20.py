"""short-20: What really happens in the polygraph room? Four steps. (STEP BY STEP, direct-question opening)"""
import math
from PIL import Image, ImageDraw
from sam5 import *
from s15 import table_scene, speech, chip
from s17 import ill, intro, cta, form
from s18 import chair

VOICE = "v20.raw"; TOTAL = 37.5  # voice 36.0 s + 1.5 s hold (re-rendered 11 Dec)
DARK = (22, 33, 58)

def steps_bar(S, n, u=1.0):
    """Four numbered dots at the top; step n highlighted (persistent 'where are we' guide)."""
    d = ImageDraw.Draw(S)
    for k in range(4):
        x = 300 + k * 160; on = (k + 1) <= n
        d.ellipse((x - 38, 30, x + 38, 106), fill=(GREEN if (k + 1) < n else BLUE) if on else (51, 65, 85))
        d.text((x, 68), str(k + 1), font=F("ExtraBold", 44), fill=WHITE, anchor="mm")
        if k < 3: d.line([(x + 44, 68), (x + 116, 68)], fill=(71, 85, 105), width=6)

def door(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(203, 213, 225))
    d.rectangle((0, 1000, W, 1260), fill=(148, 163, 184))
    d.rectangle((300, 300, 780, 1000), fill=(87, 70, 58)); d.rectangle((330, 330, 750, 1000), fill=(120, 94, 74))
    d.ellipse((690, 650, 724, 684), fill=(245, 177, 66))
    d.rounded_rectangle((380, 380, 700, 470), radius=12, fill=(248, 250, 252))
    d.text((540, 425), "POLYGRAPH", font=F("ExtraBold", 46), fill=INK, anchor="mm")
    speech(S, (90, 60, 990, 260), ["\"What really happens", "in the polygraph room?\""], 0.6 + lt / 0.3, tail=(540, 330))

def four_steps(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    pill(S, 540, 60, "4 STEPS", bg=BLUE, size=72, u=lt / 0.3)
    for k, (txt, t0) in enumerate([("Paperwork", 0.6), ("Pre-test interview", 0.9), ("The charts", 1.2), ("The review", 1.5)]):
        chip(S, 80, 260 + k * 180, str(k + 1), txt, (lt - t0) / 0.3)

def step_title(n, label, expr):
    def f(img, t, lt):
        sam_close(img, t, lt, expr=expr)
        pill(img, W / 2, 300, f"STEP {n}", bg=BLUE, size=64, u=lt / 0.3)
        pill(img, W / 2, 440, label, bg=WHITE, fg=INK, size=56, u=(lt - 0.5) / 0.3)
    return f

def paperwork(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(226, 232, 240))
    form(d, 170, 220, 910, 1100, "Consent form")
    for k in range(5): d.rounded_rectangle((240, 380 + k * 95, 840, 404 + k * 95), radius=10, fill=(203, 213, 225))
    u = ease((lt - 0.4) / 0.8)
    d.line([(300, 960), (300 + 300 * u, 960 - 30 * math.sin(u * 9))], fill=(30, 58, 138), width=8)  # signature
    steps_bar(S, 1)
    if lt > 1.8: speech(S, (380, 830, 1020, 1060), ["You can", "ask anything"], (lt - 1.8) / 0.3, tail=(700, 1120))

def interview(S, t, lt):
    table_scene(S, t, lt, bubble=["Let's go over", "every question."], bubble_t=0.4, sheet=True)
    steps_bar(S, 2)

def questions(S, t, lt):
    table_scene(S, t, lt, sheet=True)
    steps_bar(S, 2)
    for k, t0 in enumerate((0.3, 0.8, 1.3)):
        u = (lt - t0) / 0.3
        if u > 0: card(S, (60, 170 + k * 140, 560, 290 + k * 140), f"Question {k + 1}", None, u=u, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=44)
    # time bar: the interview is the long part
    u = ease((lt - 2.5) / 0.6)
    if u > 0:
        lay = layer(); g = ImageDraw.Draw(lay)
        g.rounded_rectangle((60, 990, 1020, 1200), radius=26, fill=(15, 23, 42, 240))
        g.rounded_rectangle((100, 1030, 100 + 560 * u, 1100), radius=16, fill=GREEN + (255,))
        g.rounded_rectangle((100 + 560 * u + 10, 1030, 100 + 560 * u + 10 + 200 * u, 1100), radius=16, fill=ACCENT + (255,))
        g.text((110, 1120), "Often the longest part", font=F("ExtraBold", 40), fill=(134, 239, 172, 255))
        lay = lay.crop((0, 0, W, 1260)); S.alpha_composite(lay)

def sensors(S, t, lt):
    chair(S, t, lt)
    steps_bar(S, 3)
    for k, (txt, t0) in enumerate([("Tubes around your chest", 2.1), ("A cuff on your arm", 3.5), ("Plates on your fingers", 4.6)]):
        u = (lt - t0) / 0.3
        if u > 0: card(S, (40, 150 + k * 140, 1040, 270 + k * 140), txt, None, u=u, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=46)

def repeats(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(17, 26, 46))
    steps_bar(S, 3)
    d.rounded_rectangle((70, 180, 1010, 660), radius=24, fill=(8, 13, 26), outline=(30, 41, 59), width=12)
    for r in range(3): wave_line(d, (110, 230 + r * 140, 980, 330 + r * 140), t, amp=.2, col=(ACCENT, (167, 139, 250), (125, 211, 252))[r], phase=r)
    for k, (x, q) in enumerate(((200, "Q1"), (420, "Q2"), (640, "Q1"), (860, "Q2"))):
        u = (lt - 0.3 - k * 0.45) / 0.3
        if u <= 0: continue
        d.line([(x, 200), (x, 640)], fill=AMBER, width=4)
        pill(S, x, 690, q, bg=AMBER, fg=INK, size=44, u=u)
    card(S, (90, 900, 990, 1100), "Same questions,", "asked more than once", u=(lt - 1.6) / 0.35, title_size=56)

def review(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(203, 213, 225))
    person(d, 300, 560, 1.1, shirt=(30, 41, 59), skin=(214, 170, 135), hair=(60, 60, 66))
    d.rectangle((0, 900, W, 1260), fill=(120, 113, 108)); d.rounded_rectangle((60, 860, 1020, 940), radius=16, fill=(87, 70, 58))
    d.rounded_rectangle((520, 380, 1000, 840), radius=20, fill=(8, 13, 26))
    for r in range(3): wave_line(d, (560, 430 + r * 130, 970, 530 + r * 130), t, amp=.2, col=(ACCENT, (167, 139, 250), (125, 211, 252))[r], phase=r)
    steps_bar(S, 4)
    card(S, (60, 150, 1020, 320), "The examiner", "studies the charts", u=(lt - 0.6) / 0.35, title_size=52)

def later(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    steps_bar(S, 4)
    # calendar with a later day circled + envelope
    d.rounded_rectangle((200, 220, 880, 820), radius=30, fill=(248, 250, 252))
    d.rounded_rectangle((200, 220, 880, 330), radius=30, fill=(239, 68, 68)); d.rectangle((200, 300, 880, 330), fill=(239, 68, 68))
    for r in range(4):
        for c in range(5): d.rounded_rectangle((240 + c * 125, 360 + r * 110, 330 + c * 125, 440 + r * 110), radius=10, fill=(226, 232, 240))
    u = ease((lt - 0.3) / 0.5)
    if u > 0: d.arc((600 - 70, 580 - 60, 600 + 140, 580 + 100), 0, int(360 * u), fill=GREEN, width=12)
    card(S, (110, 920, 970, 1100), "The result may", "come later", u=(lt - 0.6) / 0.35, title_size=56)

SCENES = [
    (0.0, 2.6, ill(door, "think")),
    (2.6, 4.85, ill(four_steps, "confident")),
    (4.85, 7.6, intro),
    (7.6, 9.5, step_title(1, "Paperwork", "talk")),
    (9.5, 12.7, ill(paperwork, "smile")),
    (12.7, 15.3, ill(interview, "talk")),
    (15.3, 19.5, ill(questions, "warm")),
    (19.5, 24.1, ill(sensors, "talk")),
    (24.1, 28.5, ill(repeats, "serious")),
    (28.5, 31.2, ill(review, "think")),
    (31.2, 33.8, ill(later, "confident")),
    (33.8, TOTAL, cta),
]
CAPS = [
    (0.0, 2.6, "\"What really happens in the polygraph room?\""),
    (2.6, 4.85, "Here it is, in four steps."),
    (4.85, 7.6, "Hi, I'm Sam, your polygraph guide."),
    (7.6, 9.5, "Step one: paperwork."),
    (9.5, 12.7, "You read the consent form, and you can ask anything."),
    (12.7, 15.3, "Step two: the pre-test interview."),
    (15.3, 17.85, "The examiner goes over every question with you."),
    (17.85, 19.5, "It's often the longest part."),
    (19.5, 21.5, "Step three: the charts."),
    (21.5, 25.8, "Tubes around your chest, a cuff on your arm, small plates on your fingers."),
    (25.8, 28.5, "The same questions, asked more than once."),
    (28.5, 30.3, "Step four: the review."),
    (30.3, 33.8, "The examiner studies the charts. The result may come later."),
    (33.8, TOTAL, "Want the full guide? Link in bio."),
]
