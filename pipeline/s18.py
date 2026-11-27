"""short-18: Can a polygraph read your mind? ("A REAL QUESTION ANSWERED" format)."""
import math
from PIL import Image, ImageDraw
from sam5 import *
from s13 import chair_spike
from s15 import table_scene, speech, chip
from s17 import ill, intro, cta

VOICE = "v18.raw"; TOTAL = 31.8

def chair(S, t, lt, spike=0.0, card_lines=None):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(17, 26, 46))
    d.rounded_rectangle((290, 560, 790, 1140), radius=60, fill=(30, 30, 36))
    d.rounded_rectangle((200, 880, 330, 940), radius=20, fill=(40, 40, 48)); d.rounded_rectangle((750, 880, 880, 940), radius=20, fill=(40, 40, 48))
    person(d, 540, 640, 1.0, shirt=(100, 116, 139)); arms_on_rests(d, 540, 640, 1.0, (100, 116, 139), (222, 178, 140))

def brain(d, cx, cy, r, col=(244, 114, 182)):
    for dx, dy, k in ((-.45, -.2, .6), (.0, -.42, .62), (.45, -.2, .6), (-.35, .25, .55), (.35, .25, .55)):
        d.ellipse((cx + dx * r - k * r, cy + dy * r - k * r, cx + dx * r + k * r, cy + dy * r + k * r), fill=col)
    d.line([(cx, cy - r * .9), (cx, cy + r * .7)], fill=(190, 70, 130), width=max(3, int(r * .08)))

def question(S, t, lt):
    chair(S, t, lt)
    speech(S, (90, 100, 990, 380), ["\"Can a polygraph", "read my mind?\""], lt / 0.3, tail=(540, 470))

def messages(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(226, 232, 240))
    d.rounded_rectangle((250, 60, 830, 1220), radius=60, fill=(15, 23, 42)); d.rounded_rectangle((280, 130, 800, 1150), radius=24, fill=(248, 250, 252))
    for k, t0 in enumerate((0.0, 0.35, 0.7, 1.05)):
        u = (lt - t0) / 0.2
        if u <= 0: continue
        y = 170 + k * 230; x = 300 if k % 2 == 0 else 360
        lay = layer(); g = ImageDraw.Draw(lay)
        g.rounded_rectangle((x, y, x + 420, y + 180), radius=36, fill=(219, 234, 254, 255))
        g.text((x + 30, y + 30), "Can it read", font=F("ExtraBold", 44), fill=INK); g.text((x + 30, y + 92), "my mind?", font=F("ExtraBold", 44), fill=INK)
        lay = lay.crop((0, 0, W, 1260)); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * ease(u)))); S.alpha_composite(lay)

def short_no(img, t, lt):
    sam_close(img, t, lt, expr="shake")
    pill(img, W / 2, 300, "SHORT ANSWER", bg=WHITE, fg=INK, size=56, u=lt / 0.3)
    stamp(img, "NO", W / 2, 560, RED, (lt - 0.85) / 0.35, ang=-8, size=170)

def body_not_thoughts(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(22, 33, 58))
    # left: body (records) ✓ ; right: thought cloud (doesn't) ✗
    person(d, 280, 420, 1.0, shirt=(37, 99, 235))
    wave_line(d, (80, 900, 480, 1000), t, amp=.3, col=ACCENT)
    badge(d, 280, 1100, True, r=56)
    u = (lt - 1.6) / 0.35
    if u > 0:
        lay = layer(); g = ImageDraw.Draw(lay)
        for cx, cy, r in ((800, 420, 170), (690, 470, 110), (910, 480, 110), (800, 560, 120)):
            g.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(248, 250, 252, 255))
        brain(g, 800, 470, 90)
        g.ellipse((640, 730, 680, 770), fill=(248, 250, 252, 255)); g.ellipse((690, 790, 712, 812), fill=(248, 250, 252, 255))
        badge(g, 800, 1100, False, r=56)
        lay = lay.crop((0, 0, W, 1260)); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * ease(u)))); S.alpha_composite(lay)
    d = ImageDraw.Draw(S)
    d.text((280, 110), "Your body", font=F("ExtraBold", 56), fill=WHITE, anchor="ma")
    if lt > 1.6: d.text((800, 110), "Your thoughts", font=F("ExtraBold", 56), fill=WHITE, anchor="ma")

def three_signals(S, t, lt):
    chair(S, t, lt)
    for k, (txt, t0) in enumerate([("Breathing", 0.1), ("Heart rate & blood pressure", 0.9), ("Sweat on fingertips", 2.4)]):
        u = (lt - t0) / 0.3
        if u > 0: card(S, (40, 60 + k * 150, 1040, 190 + k * 150), txt, None, u=u, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=48)

def no_lie_signal(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(17, 26, 46))
    L_chart = __import__("look3").chart_screen
    L_chart(d, (90, 120, 990, 620), t=t * 2)
    card(S, (110, 760, 970, 940), "No lie signal", "in those lines", u=(lt - 0.5) / 0.35, icon=lambda dd, x, y: badge(dd, x, y, False), title_size=58)

def compares(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(17, 26, 46))
    d.rounded_rectangle((70, 140, 1010, 620), radius=24, fill=(8, 13, 26), outline=(30, 41, 59), width=12)
    wave_line(d, (110, 220, 980, 560), t, amp=.18, col=ACCENT)
    for k, x in enumerate((230, 540, 850)):
        u = (lt - 0.4 - k * 0.5) / 0.3
        if u <= 0: continue
        d.line([(x, 170), (x, 600)], fill=AMBER, width=4)
        pill(S, x, 650, f"Q{k + 1}", bg=AMBER, fg=INK, size=48, u=u)
    card(S, (90, 860, 990, 1060), "Compares reactions", "across different questions", u=(lt - 1.8) / 0.35, title_size=54)

def opinion(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(203, 213, 225))
    person(d, 300, 560, 1.1, shirt=(30, 41, 59), skin=(214, 170, 135), hair=(60, 60, 66))
    d.rectangle((0, 900, W, 1260), fill=(120, 113, 108)); d.rounded_rectangle((60, 860, 1020, 940), radius=16, fill=(87, 70, 58))
    d.rounded_rectangle((520, 380, 1000, 840), radius=20, fill=(8, 13, 26))
    for r in range(3): wave_line(d, (560, 430 + r * 130, 970, 530 + r * 130), t, amp=.2, col=(ACCENT, (167, 139, 250), (125, 211, 252))[r], phase=r)
    card(S, (60, 100, 1020, 290), "Result = the examiner's", "opinion of the charts", u=(lt - 0.3) / 0.35, title_size=52)

def no_window(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(22, 33, 58))
    # head silhouette with a closed window where the brain would be
    d.ellipse((290, 200, 790, 760), fill=(100, 116, 139)); d.rounded_rectangle((440, 700, 640, 900), radius=30, fill=(100, 116, 139))
    d.rounded_rectangle((420, 330, 660, 570), radius=12, fill=(30, 58, 138), outline=(203, 213, 225), width=12)
    d.line([(540, 330), (540, 570)], fill=(203, 213, 225), width=10); d.line([(420, 450), (660, 450)], fill=(203, 213, 225), width=10)
    if lt > 0.4: badge(d, 700, 300, False, r=70)
    card(S, (110, 960, 970, 1140), "Not a window", "into your head", u=(lt - 0.2) / 0.35, title_size=58)

def ask_sam(img, t, lt):
    def top(img, t, lt):
        card(img, (110, 340, 970, 560), "Got a question for Sam?", "Ask it in the comments", u=lt / 0.35, title_size=54)
        if lt > 0.8:
            lay = layer(); g = ImageDraw.Draw(lay); u = ease((lt - 0.8) / 0.3)
            cx, cy = 870, 640
            g.rounded_rectangle((cx - 90, cy - 60, cx + 90, cy + 50), radius=30, fill=AMBER + (255,))
            g.polygon([(cx - 40, cy + 45), (cx - 10, cy + 45), (cx - 50, cy + 90)], fill=AMBER + (255,))
            g.text((cx, cy - 5), "?", font=F("ExtraBold", 80), fill=INK, anchor="mm")
            comp(img, lay, u)
    sam_desk(img, t, lt, expr="warm", top=top)

SCENES = [
    (0.0, 2.3, ill(question, "think")),
    (2.3, 3.95, ill(messages, "smile")),
    (3.95, 5.75, short_no),
    (5.75, 8.45, intro),
    (8.45, 11.55, ill(body_not_thoughts, "talk")),
    (11.55, 15.75, ill(three_signals, "talk")),
    (15.75, 18.1, ill(no_lie_signal, "serious")),
    (18.1, 21.4, ill(compares, "think")),
    (21.4, 24.4, ill(opinion, "talk")),
    (24.4, 26.4, ill(no_window, "confident")),
    (26.4, 29.05, ask_sam),
    (29.05, TOTAL, cta),
]
CAPS = [
    (0.0, 2.3, "\"Can a polygraph read my mind?\""),
    (2.3, 3.95, "We hear that one a lot."),
    (3.95, 5.75, "Short answer: no."),
    (5.75, 8.45, "Hi, I'm Sam, your polygraph guide."),
    (8.45, 11.55, "A polygraph records your body, not your thoughts:"),
    (11.55, 15.75, "your breathing, your heart rate and blood pressure, and sweat on your fingertips."),
    (15.75, 18.1, "There's no lie signal in those lines."),
    (18.1, 21.4, "The examiner compares how you react to different questions."),
    (21.4, 24.4, "And the result is the examiner's opinion of the charts."),
    (24.4, 26.4, "Not a window into your head."),
    (26.4, 29.05, "Got a question for Sam? Ask it in the comments."),
    (29.05, TOTAL, "Want the full guide? Link in bio."),
]
