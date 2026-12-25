"""short-25: The one mistake with nerves: fighting them (THE ONE MISTAKE, 3rd; quote opening like short-22; broad topic; 25 Dec)."""
import math
from PIL import Image, ImageDraw
from sam5 import *
from s15 import table_scene, speech, chip
from s17 import ill, intro, cta
from s18 import chair
from s23 import fade_in, bubbles

VOICE = "v25.raw"; TOTAL = 38.62  # voice 37.12 s + 1.5 s hold (11 Dec rule)
DARK = (22, 33, 58)

# ---------- scenes ----------
def the_quote(S, t, lt):
    chair(S, t, lt)
    speech(S, (60, 90, 1020, 380), ["\"I just have to stay", "totally calm...\""], lt / 0.3, tail=(540, 520))
    if lt > 2.5: pill(S, 540, 440, "\"...if I'm nervous, I'll fail.\"", bg=AMBER, fg=INK, size=48, u=(lt - 2.5) / 0.3)

def familiar(S, t, lt):
    bubbles(S, lt, [("\"Stay calm!\"", 120, 200, 0.0), ("\"Don't look nervous.\"", 330, 420, 0.2), ("\"Relax!\"", 160, 640, 0.4)])
    d = ImageDraw.Draw(S)
    if lt > 0.6: d.text((W / 2, 1000), "?", font=F("ExtraBold", 170), fill=AMBER, anchor="mm")

def the_mistake(img, t, lt):
    sam_close(img, t, lt, expr="serious")
    pill(img, W / 2, 300, "THE ONE MISTAKE", bg=RED, size=64, u=(lt - 0.6) / 0.35)
    pill(img, W / 2, 440, "fighting your nerves", bg=WHITE, fg=INK, size=52, u=(lt - 2.4) / 0.3)

def expect(S, t, lt):
    table_scene(S, t, lt, bubble=["\"Nervous?", "That's normal.\""], bubble_t=0.3)
    pill(S, 540, 1040, "ALMOST EVERYONE IS", bg=GREEN, size=56, u=(lt - 2.0) / 0.3)

def compares(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    d.rounded_rectangle((70, 120, 1010, 760), radius=24, fill=(8, 13, 26), outline=(30, 41, 59), width=10)
    for k, (lab, h, t0) in enumerate([("Q1", 0.55, 0.2), ("Q2", 0.6, 0.5), ("Q3", 0.5, 0.8)]):
        u = ease((lt - t0) / 0.5); x = 200 + k * 270
        d.rounded_rectangle((x, 680 - 460 * h * u, x + 150, 680), radius=14, fill=(ACCENT, (167, 139, 250), (125, 211, 252))[k])
        d.text((x + 75, 700), lab, font=F("ExtraBold", 44), fill=WHITE, anchor="ma")
    card(S, (90, 860, 990, 1050), "Compared between", "questions", u=(lt - 1.2) / 0.35, title_size=52)

def not_lying(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(226, 232, 240))
    pill(S, 540, 260, "NERVOUS", bg=AMBER, fg=INK, size=90, u=lt / 0.3)
    d = ImageDraw.Draw(S)
    if lt > 0.6: d.text((W / 2, 520), "=", font=F("ExtraBold", 160), fill=(100, 116, 139), anchor="mm")
    u = (lt - 0.9) / 0.3
    if u > 0:
        lay = layer(); g = ImageDraw.Draw(lay); k = ease(u)
        g.line([(440, 600), (440 + 200 * k, 440)], fill=RED + (255,), width=22)
        fade_in(S, lay, 1)
    pill(S, 540, 720, "LYING", bg=(100, 116, 139), size=90, u=(lt - 0.6) / 0.3)
    card(S, (90, 900, 990, 1080), "Not read as lying", "on its own", u=(lt - 1.4) / 0.35, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=52)

def force_calm(S, t, lt):
    chair(S, t, lt)
    d = ImageDraw.Draw(S)
    for k in range(3):  # tension marks around the head
        a = -2.4 + k * 0.6; r0, r1 = 150, 210
        d.line([(540 + r0 * math.cos(a), 470 + r0 * math.sin(a)), (540 + r1 * math.cos(a), 470 + r1 * math.sin(a))], fill=AMBER, width=12)
        a2 = -0.74 - k * 0.6
        d.line([(540 + r0 * math.cos(a2), 470 + r0 * math.sin(a2)), (540 + r1 * math.cos(a2), 470 + r1 * math.sin(a2))], fill=AMBER, width=12)
    stamp(S, "FORCING CALM", 540, 200, RED, (lt - 0.3) / 0.4, ang=-6, size=90)

def unusual(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(17, 26, 46))
    d.rounded_rectangle((70, 140, 1010, 700), radius=24, fill=(8, 13, 26), outline=(30, 41, 59), width=12)
    wave_line(d, (110, 180, 980, 330), t, amp=.03, col=ACCENT)                       # unnaturally flat
    wave_line(d, (110, 340, 980, 500), t, amp=.45, spike=0.7, col=(248, 113, 113), phase=1)  # jumpy
    wave_line(d, (110, 510, 980, 670), t, amp=.2, col=(125, 211, 252), phase=2)
    if lt > 0.8: d.text((900, 420), "?", font=F("ExtraBold", 150), fill=AMBER, anchor="mm")
    card(S, (90, 820, 990, 1010), "Charts can look", "unusual", u=(lt - 0.6) / 0.35, title_size=52)

def breathe(S, t, lt):
    chair(S, t, lt)
    d = ImageDraw.Draw(S)
    d.rounded_rectangle((60, 90, 1020, 300), radius=24, fill=(8, 13, 26))
    wave_line(d, (100, 110, 980, 280), t, amp=.2, col=(125, 211, 252))
    card(S, (90, 330, 640, 470), "Breathe normally", None, u=(lt - 0.3) / 0.3, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=44)
    card(S, (60, 1000, 600, 1140), "Sit as asked", None, u=(lt - 1.4) / 0.3, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=44)

def say_so(S, t, lt):
    table_scene(S, t, lt, cand_bubble=["\"I'm a bit", "nervous today.\""], cand_t=0.2)
    pill(S, 380, 1010, "PRE-TEST INTERVIEW", bg=BLUE, size=46, u=(lt - 1.2) / 0.3)

SCENES = [
    (0.0, 4.6, ill(the_quote, "surprised")),
    (4.6, 5.84, ill(familiar, "think")),
    (5.84, 8.4, intro),
    (8.4, 12.3, the_mistake),
    (12.3, 16.5, ill(expect, "warm")),
    (16.5, 19.6, ill(compares, "think")),
    (19.6, 22.6, ill(not_lying, "confident")),
    (22.6, 25.0, ill(force_calm, "concerned")),
    (25.0, 28.5, ill(unusual, "serious")),
    (28.5, 31.9, ill(breathe, "warm")),
    (31.9, 35.0, ill(say_so, "talk")),
    (35.0, TOTAL, cta),
]
CAPS = [
    (0.0, 2.5, "\"I just have to stay totally calm.\""),
    (2.5, 4.6, "\"If I'm nervous, I'll fail.\""),
    (4.6, 5.84, "Sound familiar?"),
    (5.84, 8.4, "Hi, I'm Sam, your polygraph guide."),
    (8.4, 10.9, "That thought leads to the one mistake:"),
    (10.9, 12.3, "fighting your nerves."),
    (12.3, 14.3, "Examiners expect nerves."),
    (14.3, 16.5, "Almost everyone in that chair is nervous."),
    (16.5, 19.6, "The test compares your reactions between questions,"),
    (19.6, 22.6, "so being nervous on its own isn't read as lying."),
    (22.6, 25.0, "But trying hard to force yourself calm,"),
    (25.0, 28.5, "or to control your body, can make your charts look unusual."),
    (28.5, 31.9, "So breathe normally, sit the way the examiner asks,"),
    (31.9, 35.0, "and if you're nervous, just say so in the pre-test interview."),
    (35.0, TOTAL, "Want the full guide? Link in bio."),
]
