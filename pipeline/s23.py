"""short-23: "Just tell the truth and you'll pass." Myth or fact? (MYTH OR FACT + a quote opening, broad topic; 18 Dec)."""
import math
from PIL import Image, ImageDraw
from sam5 import *
from s15 import table_scene, speech, chip
from s17 import ill, intro, cta, two_people, form
from s18 import three_signals

VOICE = "v23.raw"; TOTAL = 36.8  # voice 35.28 s + 1.5 s hold (11 Dec rule)
DARK = (22, 33, 58)

def fade_in(S, lay, u):
    lay = lay.crop((0, 0, W, 1260)); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * ease(u)))); S.alpha_composite(lay)

def bubbles(S, lt, msgs, bgc=(30, 41, 59)):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=bgc)
    for txt, x, y, t0 in msgs:
        u = (lt - t0) / 0.25
        if u <= 0: continue
        lay = layer(); g = ImageDraw.Draw(lay); f = F("ExtraBold", 54); w = f.getlength(txt) + 70; dy = 20 * (1 - ease(u))
        g.rounded_rectangle((x, y + dy, x + w, y + 120 + dy), radius=40, fill=(248, 250, 252, 255))
        g.text((x + 35, y + 30 + dy), txt, font=f, fill=INK)
        fade_in(S, lay, u)

# ---------- scenes ----------
def quote(S, t, lt):
    two_people(S, t, lt, ["\"Just tell the truth,", "you'll pass. Easy.\""], ["?"], 0.0, 99)

def everyone(S, t, lt):
    bubbles(S, lt, [("\"Just be honest!\"", 110, 120, 0.0), ("\"You'll be fine.\"", 470, 300, 0.25), ("\"Easy.\"", 160, 480, 0.5),
                    ("\"Nothing to worry about.\"", 90, 660, 0.75)])
    pill(S, 250, 900, "MYTH", bg=RED, size=70, u=(lt - 1.35) / 0.3)
    pill(S, 680, 900, "OR FACT?", bg=GREEN, size=70, u=(lt - 1.6) / 0.3)

def half_true(img, t, lt):
    sam_close(img, t, lt, expr="confident")
    stamp(img, "HALF TRUE", W / 2, 360, AMBER, lt / 0.35, ang=-6, size=120)
    pill(img, W / 2, 560, "Truth: the only right way", bg=WHITE, fg=INK, size=50, u=(lt - 1.2) / 0.3)

def no_truth_meter(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(17, 26, 46))
    # a "truth meter" that doesn't exist
    d.rounded_rectangle((170, 160, 910, 700), radius=30, fill=(30, 41, 59), outline=(71, 85, 105), width=8)
    d.text((540, 220), "TRUTH DETECTOR", font=F("ExtraBold", 58), fill=(148, 163, 184), anchor="ma")
    d.arc((290, 330, 790, 830), 200, 340, fill=(71, 85, 105), width=30)
    a = math.radians(270 + 40 * math.sin(t * 3))
    d.line([(540, 580), (540 + 200 * math.cos(a), 580 + 200 * math.sin(a))], fill=(148, 163, 184), width=12)
    u = (lt - 0.6) / 0.3
    if u > 0:
        lay = layer(); g = ImageDraw.Draw(lay); k = ease(u)
        g.line([(200, 190), (200 + 680 * k, 190 + 480 * k)], fill=RED + (255,), width=26)
        g.line([(880, 190), (880 - 680 * k, 190 + 480 * k)], fill=RED + (255,), width=26)
        fade_in(S, lay, 1)
    card(S, (90, 800, 740, 960), "Doesn't exist", None, u=(lt - 1.0) / 0.35, icon=lambda dd, x, y: badge(dd, x, y, False), title_size=54)

def misread(S, t, lt):
    table_scene(S, t, lt)
    speech(S, (30, 130, 520, 330), ["\"Have you", "EVER...\""], lt / 0.3, tail=(250, 420))
    speech(S, (560, 230, 1050, 430), ["\"Wait, does", "that count?\""], (lt - 1.0) / 0.3, tail=(810, 470))

def shows_up(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    d.rounded_rectangle((60, 60, 1020, 470), radius=24, fill=(8, 13, 26), outline=(30, 41, 59), width=12)
    sp = max(0.0, min(1.6, (lt - 2.4) * 1.2))
    wave_line(d, (100, 90, 990, 210), t, amp=.2, col=ACCENT)
    wave_line(d, (100, 210, 990, 330), t, amp=.2, spike=sp * .6, col=(167, 139, 250), phase=1)
    wave_line(d, (100, 330, 990, 450), t * 1.8, amp=.22, freq=.6, spike=sp, col=(248, 113, 113), phase=2)
    def moon(dd, x, y):
        dd.ellipse((x - 34, y - 34, x + 34, y + 34), fill=(30, 41, 59)); dd.ellipse((x - 18, y - 44, x + 44, y + 18), fill=WHITE)
    def pillico(dd, x, y):
        dd.rounded_rectangle((x - 40, y - 18, x + 40, y + 18), radius=18, fill=AMBER); dd.rectangle((x, y - 18, x + 40, y + 18), fill=WHITE)
        dd.rounded_rectangle((x - 40, y - 18, x + 40, y + 18), radius=18, outline=INK, width=3)
    card(S, (40, 560, 1040, 720), "A sleepless night", None, u=lt / 0.35, icon=moon, title_size=52)
    card(S, (40, 760, 1040, 920), "A medication nobody mentioned", None, u=(lt - 1.3) / 0.35, icon=pillico, title_size=42)
    pill(S, 400, 1040, "IT SHOWS UP", bg=RED, size=56, u=(lt - 2.9) / 0.3)

def pretest(S, t, lt):
    table_scene(S, t, lt, wall=(219, 234, 254), bubble=["\"Let's go over", "every question.\""], bubble_t=0.3)
    pill(S, 370, 1080, "PRE-TEST INTERVIEW", bg=BLUE, size=48, u=lt / 0.3)

def two_asks(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(226, 232, 240))
    form(d, 170, 520, 910, 1180, "Before the charts")
    chip(S, 60, 120, "1", "Ask what each question means", lt / 0.3)
    chip(S, 60, 290, "2", "Mention what affects you today", (lt - 2.0) / 0.3)
    for k in range(4):
        u = ease((lt - 0.6 - k * 0.7) / 0.5)
        if u > 0:
            badge(d, 260, 680 + k * 110, True, r=30); d.rounded_rectangle((320, 670 + k * 110, 320 + 440 * u, 694 + k * 110), radius=10, fill=(30, 58, 138))

def honest_prepared(img, t, lt):
    sam_close(img, t, lt, expr="confident")
    pill(img, W / 2 - 200, 330, "HONEST", bg=GREEN, size=66, u=lt / 0.3)
    pill(img, W / 2 + 210, 330, "+ PREPARED", bg=BLUE, size=66, u=(lt - 0.75) / 0.3)

SCENES = [
    (0.0, 3.1, ill(quote, "surprised")),
    (3.1, 6.05, ill(everyone, "think")),
    (6.05, 8.9, intro),
    (8.9, 12.5, half_true),
    (12.5, 14.8, ill(no_truth_meter, "serious")),
    (14.8, 17.95, ill(three_signals, "talk")),
    (17.95, 20.15, ill(misread, "think")),
    (20.15, 24.95, ill(shows_up, "concerned")),
    (24.95, 27.35, ill(pretest, "warm")),
    (27.35, 31.45, ill(two_asks, "talk")),
    (31.45, 33.25, honest_prepared),
    (33.25, TOTAL, cta),
]
CAPS = [
    (0.0, 3.1, "\"Just tell the truth, and you'll pass. Easy.\""),
    (3.1, 6.05, "Everyone says it. Myth or fact?"),
    (6.05, 8.9, "Hi, I'm Sam, your polygraph guide."),
    (8.9, 12.5, "Half true. Telling the truth is the only right way."),
    (12.5, 14.8, "But a polygraph doesn't detect truth."),
    (14.8, 17.95, "It records your breathing, your heart rate, and your sweat."),
    (17.95, 20.15, "So a question you understood differently,"),
    (20.15, 22.2, "a sleepless night, or a medication nobody mentioned"),
    (22.2, 24.95, "can all show up in the charts."),
    (24.95, 27.35, "That's why the pre-test interview matters."),
    (27.35, 29.2, "Ask what every question means,"),
    (29.2, 31.45, "and mention anything that affects you today."),
    (31.45, 33.25, "Honest, and prepared."),
    (33.25, TOTAL, "Want the full guide? Link in bio."),
]
