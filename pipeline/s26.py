"""short-26: 3 things to know before any polygraph (3 THINGS TO KNOW, 3rd; two clashing quotes; broadest topic yet = the week's test; 25 Dec)."""
import math
from PIL import Image, ImageDraw
from sam5 import *
from s15 import table_scene, speech, chip
from s17 import ill, intro, cta, two_people
from s18 import chair
from s23 import fade_in, bubbles

VOICE = "v26.raw"; TOTAL = 34.22  # voice 32.72 s + 1.5 s hold (11 Dec rule)
DARK = (22, 33, 58)

# ---------- scenes ----------
def quotes(S, t, lt):
    two_people(S, t, lt, ["\"It's ten minutes", "on a machine.\""], ["\"No way, it", "takes all day.\""], 0.0, 1.9)

def everyone(S, t, lt):
    bubbles(S, lt, [("\"20 minutes!\"", 110, 140, 0.0), ("\"An hour?\"", 560, 320, 0.25), ("\"All day.\"", 160, 500, 0.5), ("\"Just a machine.\"", 420, 680, 0.75)])
    d = ImageDraw.Draw(S)
    if lt > 1.3: d.text((W / 2, 1060), "?", font=F("ExtraBold", 150), fill=AMBER, anchor="mm")

def title3(img, t, lt):
    sam_close(img, t, lt, expr="confident")
    pill(img, W / 2, 300, "3 THINGS TO KNOW", bg=BLUE, size=64, u=lt / 0.35)
    pill(img, W / 2, 440, "before any polygraph", bg=WHITE, fg=INK, size=50, u=(lt - 0.8) / 0.3)

def talking(S, t, lt):
    table_scene(S, t, lt, bubble=["\"Let's go over", "each question.\""], bubble_t=0.5)
    pill(S, 330, 1010, "1: MOSTLY TALKING", bg=BLUE, size=46, u=(lt - 0.2) / 0.3)

def hours(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    chip(S, 60, 90, "1", "Mostly talking", 1.0)
    clock(d, 300, 470, 170, 9 + int(lt * 0.8) % 4, int(lt * 40) % 60)
    pill(S, 760, 420, "2-4 HOURS", bg=AMBER, fg=INK, size=64, u=(lt - 0.2) / 0.3)
    # time split bar: interview vs charts
    u = ease((lt - 1.6) / 0.6)
    if u > 0:
        d.rounded_rectangle((90, 700, 90 + 760 * u, 820), radius=20, fill=BLUE)
        d.rounded_rectangle((870, 700, 870 + 120 * u, 820), radius=20, fill=(248, 113, 113))
        if u > 0.9:
            d.text((470, 760), "Interview", font=F("ExtraBold", 54), fill=WHITE, anchor="mm")
            d.text((930, 850), "Charts", font=F("Bold", 38), fill=LIGHT, anchor="ma")

def charts_short(S, t, lt):
    chair(S, t, lt)
    d = ImageDraw.Draw(S)
    d.rounded_rectangle((60, 230, 1020, 420), radius=24, fill=(8, 13, 26))
    wave_line(d, (100, 250, 980, 400), t, amp=.25, col=ACCENT)
    chip(S, 60, 90, "2", "The charts are short", lt / 0.3)

def rounds(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(226, 232, 240))
    for k in range(3):
        u = (lt - 0.2 - k * 0.5) / 0.3
        if u <= 0: continue
        lay = layer(); g = ImageDraw.Draw(lay); x, y = 110 + k * 40, 180 + k * 260; dy = 25 * (1 - ease(u))
        g.rounded_rectangle((x, y + dy, x + 820, y + 210 + dy), radius=22, fill=(248, 250, 252, 255), outline=(148, 163, 184, 255), width=5)
        g.text((x + 40, y + 35 + dy), f"Round {k + 1}", font=F("ExtraBold", 48), fill=INK)
        for j, w in enumerate(("YES", "NO", "YES")):
            g.rounded_rectangle((x + 40 + j * 180, y + 115 + dy, x + 190 + j * 180, y + 180 + dy), radius=16, fill=(GREEN if w == "YES" else (100, 116, 139)) + (255,))
            g.text((x + 115 + j * 180, y + 148 + dy), w, font=F("ExtraBold", 36), fill=WHITE, anchor="mm")
        fade_in(S, lay, u)
    pill(S, 540, 1080, "SAME FEW QUESTIONS", bg=BLUE, size=52, u=(lt - 1.6) / 0.3)

def reading(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(203, 213, 225))
    chip(S, 60, 90, "3", "The examiner reads them", lt / 0.3)
    d.rounded_rectangle((90, 270, 990, 760), radius=24, fill=(8, 13, 26), outline=(30, 41, 59), width=12)
    for r in range(3): wave_line(d, (130, 300 + r * 145, 950, 410 + r * 145), t, amp=.22, col=(ACCENT, (167, 139, 250), (125, 211, 252))[r], phase=r)
    u = (lt - 0.7) / 0.35
    if u > 0:  # magnifier = a person's reading, not a machine verdict
        lay = layer(); g = ImageDraw.Draw(lay); k = ease(u)
        g.ellipse((560, 380, 820, 640), outline=(248, 250, 252, 255), width=18); g.line([(790, 610), (900, 740)], fill=(248, 250, 252, 255), width=30)
        fade_in(S, lay, k)
    card(S, (90, 860, 990, 1040), "A person's reading", "not a machine verdict", u=(lt - 1.4) / 0.35, title_size=50)

def inconclusive(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    d.rounded_rectangle((200, 200, 880, 900), radius=24, fill=(248, 250, 252))
    d.text((540, 260), "RESULT", font=F("ExtraBold", 56), fill=INK, anchor="ma")
    d.text((540, 560), "?", font=F("ExtraBold", 260), fill=AMBER, anchor="mm")
    stamp(S, "INCONCLUSIVE", 540, 800, AMBER, (lt - 0.3) / 0.4, ang=-6, size=78)

def ask_when(S, t, lt):
    table_scene(S, t, lt, cand_bubble=["\"How and when", "will I hear?\""], cand_t=0.2)
    pill(S, 380, 1010, "ASK BEFORE YOU LEAVE", bg=BLUE, size=46, u=(lt - 0.9) / 0.3)

SCENES = [
    (0.0, 4.2, ill(quotes, "surprised")),
    (4.2, 6.85, ill(everyone, "think")),
    (6.85, 9.5, intro),
    (9.5, 11.8, title3),
    (11.8, 13.7, ill(talking, "talk")),
    (13.7, 17.8, ill(hours, "warm")),
    (17.8, 20.4, ill(charts_short, "confident")),
    (20.4, 23.2, ill(rounds, "talk")),
    (23.2, 26.7, ill(reading, "serious")),
    (26.7, 28.4, ill(inconclusive, "concerned")),
    (28.4, 30.6, ill(ask_when, "warm")),
    (30.6, TOTAL, cta),
]
CAPS = [
    (0.0, 1.9, "\"It's ten minutes on a machine.\""),
    (1.9, 4.2, "\"No way, it takes all day.\""),
    (4.2, 6.85, "Everyone has a guess about the polygraph."),
    (6.85, 9.5, "Hi, I'm Sam, your polygraph guide."),
    (9.5, 11.8, "Three things to know before yours."),
    (11.8, 13.7, "One: it's mostly talking."),
    (13.7, 15.9, "Many exams take two to four hours,"),
    (15.9, 17.8, "and most of that is the interview."),
    (17.8, 20.4, "Two: the charts are short."),
    (20.4, 23.2, "The same few yes-or-no questions, asked a few times."),
    (23.2, 26.7, "Three: the result is the examiner's reading of your charts."),
    (26.7, 28.4, "It can also be inconclusive,"),
    (28.4, 30.6, "so ask how and when you'll hear it."),
    (30.6, TOTAL, "Want the full guide? Link in bio."),
]
