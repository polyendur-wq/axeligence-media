"""short-24: The polygraph interview: wrong or right? (WRONG OR RIGHT + two-clashing-quotes opening: the week's test; 18 Dec)."""
import math
from PIL import Image, ImageDraw
from sam5 import *
from s15 import table_scene, speech, chip
from s17 import ill, intro, cta, two_people, form
from s23 import bubbles, fade_in

VOICE = "v24.raw"; TOTAL = 32.8  # voice 31.28 s + 1.5 s hold
DARK = (22, 33, 58)

def quotes(S, t, lt):
    two_people(S, t, lt, ["\"Say as little", "as possible.\""], ["\"No, tell them your", "whole life story.\""], 0.0, 2.0)

def advice(S, t, lt):
    bubbles(S, lt, [("\"Keep it short!\"", 110, 120, 0.0), ("\"Tell them everything!\"", 330, 300, 0.3), ("\"Stay quiet!\"", 140, 480, 0.6),
                    ("\"Explain it all!\"", 470, 660, 0.9)])
    d = ImageDraw.Draw(S)
    if lt > 1.5: d.text((W / 2, 960), "?", font=F("ExtraBold", 170), fill=AMBER, anchor="mm")

def title(img, t, lt):
    sam_close(img, t, lt, expr="talk")
    pill(img, W / 2, 300, "THE POLYGRAPH INTERVIEW", bg=BLUE, size=54, u=lt / 0.3)
    pill(img, W / 2 - 190, 430, "WRONG", bg=RED, size=58, u=(lt - 0.15) / 0.3)
    pill(img, W / 2 + 200, 430, "RIGHT?", bg=GREEN, size=58, u=(lt - 0.75) / 0.3)

def too_little(S, t, lt):
    table_scene(S, t, lt, wall=(203, 213, 225))
    speech(S, (30, 130, 540, 330), ["\"Anything else", "we should know?\""], lt / 0.3, tail=(250, 420))
    speech(S, (640, 260, 980, 420), ["\"...No.\""], (lt - 0.8) / 0.3, tail=(810, 470))
    stamp(S, "WRONG", 540, 640, RED, (lt - 1.7) / 0.4, size=140)

def every_question(S, t, lt):
    table_scene(S, t, lt, wall=(219, 234, 254), bubble=["\"Let's go over", "every question.\""], bubble_t=0.1)
    for k in range(3):
        u = (lt - 1.0 - k * 0.45) / 0.3
        if u > 0: card(S, (60 + k * 230, 990, 270 + k * 230, 1110), f"Q{k + 1}", None, u=u, icon=lambda dd, x, y: badge(dd, x, y, True, r=30), title_size=48)

def bring_up(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    clock(d, 540, 380, 230, 10, 0)
    card(S, (90, 720, 990, 920), "This is the moment", "to bring things up", u=(lt - 0.3) / 0.35, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=54)

def life_story(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(226, 232, 240))
    # a scroll that keeps unrolling
    ln = min(1.0, lt / 1.2)
    y1 = 160 + int(900 * ease(ln))
    d.rounded_rectangle((260, 120, 820, 200), radius=40, fill=(217, 160, 90))
    d.rectangle((290, 160, 790, y1), fill=(254, 252, 232))
    for k in range(int((y1 - 200) / 60)):
        d.rounded_rectangle((330, 220 + k * 60, 750 - 80 * (k % 3), 238 + k * 60), radius=8, fill=(148, 163, 184))
    d.rounded_rectangle((260, y1 - 30, 820, y1 + 40), radius=35, fill=(217, 160, 90))
    d.text((540, 70), "My whole life story", font=F("ExtraBold", 52), fill=INK, anchor="mm")
    stamp(S, "NOT NEEDED", 540, 620, AMBER, (lt - 1.4) / 0.4, ang=-8, size=110)

def stick_to_it(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(203, 213, 225))
    form(d, 150, 140, 930, 940, "Question 3")
    d.text((220, 300), "What it covers:", font=F("Bold", 44), fill=(51, 65, 85))
    d.rounded_rectangle((220, 370, 860, 450), radius=16, fill=(219, 234, 254)); d.text((250, 385), "Only this topic", font=F("ExtraBold", 46), fill=(30, 58, 138))
    d.text((220, 520), "Your answer:", font=F("Bold", 44), fill=(51, 65, 85))
    for k in range(3):
        u = ease((lt - 0.6 - k * 0.6) / 0.5)
        if u > 0: d.rounded_rectangle((220, 600 + k * 90, 220 + (620 - 60 * k) * u, 626 + k * 90), radius=10, fill=(30, 58, 138))
    card(S, (60, 1000, 740, 1160), "Honest and full", None, u=(lt - 2.2) / 0.35, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=52)

def ask_it(S, t, lt):
    table_scene(S, t, lt, wall=(219, 234, 254), cand_bubble=["\"What does 'ever'", "mean here?\""], cand_t=1.6)
    d = ImageDraw.Draw(S)
    if lt < 1.6 and lt > 0.1:
        d.text((820, 300), "?", font=F("ExtraBold", 180), fill=AMBER, anchor="mm")
    pill(S, 390, 1080, "DON'T GUESS. ASK.", bg=BLUE, size=54, u=(lt - 1.75) / 0.3)
    stamp(S, "RIGHT", 540, 640, GREEN, (lt - 3.65) / 0.35, ang=8, size=140)

SCENES = [
    (0.0, 4.6, ill(quotes, "surprised")),
    (4.6, 7.4, ill(advice, "think")),
    (7.4, 10.2, intro),
    (10.2, 11.8, title),
    (11.8, 14.3, ill(too_little, "shake")),
    (14.3, 16.95, ill(every_question, "talk")),
    (16.95, 19.2, ill(bring_up, "warm")),
    (19.2, 21.5, ill(life_story, "think")),
    (21.5, 24.8, ill(stick_to_it, "confident")),
    (24.8, 29.2, ill(ask_it, "concerned")),
    (29.2, TOTAL, cta),
]
CAPS = [
    (0.0, 2.0, "\"Say as little as possible.\""),
    (2.0, 4.6, "\"No, tell them your whole life story.\""),
    (4.6, 7.4, "Everyone has advice for the polygraph interview."),
    (7.4, 10.2, "Hi, I'm Sam, your polygraph guide."),
    (10.2, 11.8, "Wrong or right?"),
    (11.8, 14.3, "Saying as little as possible? Wrong."),
    (14.3, 16.95, "The examiner goes over every question with you,"),
    (16.95, 19.2, "so this is the moment to bring things up."),
    (19.2, 21.5, "Your whole life story? Not needed."),
    (21.5, 24.8, "Stick to what each question covers, and answer it fully."),
    (24.8, 26.5, "Not sure what a question means?"),
    (26.5, 29.2, "Don't guess. Ask. Right."),
    (29.2, TOTAL, "Want the full guide? Link in bio."),
]
