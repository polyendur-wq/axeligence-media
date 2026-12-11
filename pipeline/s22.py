"""short-22: The one mistake with medication before a polygraph (THE ONE MISTAKE, 2nd; quote opening instead of an inner thought)."""
import math
from PIL import Image, ImageDraw
from sam5 import *
from s15 import table_scene, speech, chip
from s17 import ill, intro, cta, form
from s18 import chair
from s21 import fade_in

VOICE = "v22.raw"; TOTAL = 34.2  # voice 32.72 s + 1.5 s hold
DARK = (22, 33, 58)

def bottle(d, cx, cy, s=1.0, label="Rx"):
    d.rounded_rectangle((cx - 90 * s, cy - 130 * s, cx + 90 * s, cy + 150 * s), radius=int(26 * s), fill=(251, 146, 60))
    d.rounded_rectangle((cx - 105 * s, cy - 190 * s, cx + 105 * s, cy - 125 * s), radius=int(14 * s), fill=(248, 250, 252), outline=(148, 163, 184), width=max(2, int(4 * s)))
    d.rounded_rectangle((cx - 75 * s, cy - 60 * s, cx + 75 * s, cy + 90 * s), radius=int(10 * s), fill=(255, 251, 235))
    d.text((cx, cy + 15 * s), label, font=F("ExtraBold", max(10, int(56 * s))), fill=INK, anchor="mm")

def pill_shape(d, cx, cy, s=1.0, ang=0.3):
    dx, dy = 40 * s * math.cos(ang), 40 * s * math.sin(ang); r = 22 * s
    d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=(248, 250, 252), width=int(2 * r))
    d.ellipse((cx - dx - r, cy - dy - r, cx - dx + r, cy - dy + r), fill=(96, 165, 250)); d.ellipse((cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r), fill=(248, 250, 252))

def heart(d, cx, cy, r, col=RED):
    d.ellipse((cx - r, cy - r * .7, cx, cy + r * .3), fill=col); d.ellipse((cx, cy - r * .7, cx + r, cy + r * .3), fill=col)
    d.polygon([(cx - r * .97, cy - r * .1), (cx + r * .97, cy - r * .1), (cx, cy + r)], fill=col)

# ---------- scenes ----------
def the_quote(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(219, 234, 254))
    d.rectangle((0, 980, W, 1260), fill=(148, 163, 184))
    person(d, 330, 720, 1.2, shirt=(14, 116, 144), skin=(222, 178, 140), hair=(40, 30, 25))
    d.rounded_rectangle((560, 900, 1040, 960), radius=12, fill=(87, 70, 58))  # side table
    bottle(d, 800, 760, 0.75, "BP")
    speech(S, (60, 80, 1020, 380), ["\"I'll skip my blood pressure", "pills tomorrow...\""], lt / 0.3, tail=(330, 470))
    if lt > 2.2: pill(S, 540, 450, "...so they don't mess up the polygraph", bg=WHITE, fg=INK, size=40, u=(lt - 2.2) / 0.3)

def the_mistake(img, t, lt):
    sam_close(img, t, lt, expr="serious")
    pill(img, W / 2, 300, "THE ONE MISTAKE", bg=RED, size=64, u=lt / 0.35)
    pill(img, W / 2, 440, "with medication", bg=WHITE, fg=INK, size=52, u=(lt - 0.6) / 0.3)

def dont_stop(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    bottle(d, 540, 560, 1.4, "Rx")
    stamp(S, "DON'T STOP", 540, 900, RED, (lt - 0.6) / 0.4, ang=-6, size=90)
    pill(S, 380, 1090, "OR CHANGE IT ALONE", bg=WHITE, fg=INK, size=48, u=(lt - 1.2) / 0.3)

def doctor(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(224, 242, 254))
    d.rectangle((0, 980, W, 1260), fill=(148, 163, 184))
    person(d, 300, 700, 1.1, shirt=(248, 250, 252), skin=(200, 150, 115), hair=(25, 25, 30))  # doctor in white
    d.line([(255, 640), (300, 720), (345, 640)], fill=(71, 85, 105), width=8); d.ellipse((288, 712, 312, 736), fill=(71, 85, 105))  # stethoscope
    person(d, 780, 720, 1.1, shirt=(14, 116, 144), skin=(222, 178, 140), hair=(40, 30, 25))
    speech(S, (380, 120, 1020, 360), ["Talk to", "your doctor first"], (lt - 0.2) / 0.3, tail=(420, 420))

def health(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(17, 26, 46))
    beat = 1 + 0.08 * max(0, math.sin(t * 7))
    heart(d, 540, 470, 210 * beat)
    d.rounded_rectangle((90, 760, 990, 900), radius=24, fill=(8, 13, 26))
    wave_line(d, (120, 770, 960, 890), t, amp=.3, spike=0.6, col=(248, 113, 113))
    card(S, (90, 960, 740, 1140), "Stopping suddenly", "can affect your health", u=(lt - 0.4) / 0.35, title_size=48)

def signals(S, t, lt):
    chair(S, t, lt)
    d = ImageDraw.Draw(S)
    d.rounded_rectangle((60, 100, 1020, 420), radius=24, fill=(8, 13, 26))
    for r in range(3): wave_line(d, (100, 130 + r * 95, 980, 210 + r * 95), t, amp=.25, spike=0.5 if r == 1 else 0, col=(ACCENT, (248, 113, 113), (125, 211, 252))[r], phase=r)
    pill(S, 540, 470, "AND THE SIGNALS IT RECORDS", bg=AMBER, fg=INK, size=46, u=(lt - 0.8) / 0.3)

def prescribed(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(226, 232, 240))
    bottle(d, 330, 600, 1.1, "Rx")
    d.rounded_rectangle((560, 700, 1020, 920), radius=30, fill=DARK)
    for k in range(3): pill_shape(d, 650 + k * 140, 810, 1.5, 0.4 + k * 0.5)
    card(S, (560, 330, 1030, 520), "As prescribed", None, u=(lt - 0.3) / 0.3, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=46)

def the_list(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(226, 232, 240))
    form(d, 170, 200, 910, 1080, "My medication")
    for k, (txt, t0) in enumerate([("Name", 0.2), ("Dose", 0.5), ("When I take it", 0.8)]):
        card(S, (230, 360 + k * 170, 850, 490 + k * 170), txt, None, u=(lt - t0) / 0.3, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=46)

def tell_examiner(S, t, lt):
    table_scene(S, t, lt, cand_bubble=["\"I take blood", "pressure pills.\""], cand_t=0.2)
    pill(S, 380, 1010, "PRE-TEST INTERVIEW", bg=BLUE, size=46, u=(lt - 0.6) / 0.3)

def see_it(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(203, 213, 225))
    for k in range(4):
        u = (lt - 0.15 * k) / 0.25
        if u <= 0: continue
        lay = layer(); g = ImageDraw.Draw(lay); x, y = 120 + k * 50, 200 + k * 150; dy = 25 * (1 - ease(u))
        g.rounded_rectangle((x, y + dy, x + 700, y + 230 + dy), radius=22, fill=(248, 250, 252, 255), outline=(148, 163, 184, 255), width=5)
        g.text((x + 40, y + 40 + dy), f"File {k + 1}", font=F("ExtraBold", 44), fill=INK)
        g.text((x + 40, y + 110 + dy), "Medication: noted", font=F("Bold", 40), fill=(71, 85, 105))
        badge(g, x + 620, y + 70 + dy, True, r=40)
        fade_in(S, lay, u)
    pill(S, 400, 1060, "ALL THE TIME", bg=GREEN, size=56, u=(lt - 0.8) / 0.3)

def context(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    d.rounded_rectangle((70, 160, 1010, 620), radius=24, fill=(8, 13, 26), outline=(30, 41, 59), width=12)
    for r in range(3): wave_line(d, (110, 200 + r * 135, 980, 300 + r * 135), t, amp=.2, col=(ACCENT, (167, 139, 250), (125, 211, 252))[r], phase=r)
    u = (lt - 0.4) / 0.35
    if u > 0:
        lay = layer(); g = ImageDraw.Draw(lay); dy = 30 * (1 - ease(u))
        g.rounded_rectangle((600, 560 + dy, 1000, 760 + dy), radius=20, fill=(254, 252, 232, 255), outline=AMBER + (255,), width=6)
        g.text((630, 585 + dy), "Note:", font=F("ExtraBold", 44), fill=INK)
        g.text((630, 650 + dy), "BP medication", font=F("Bold", 40), fill=INK)
        fade_in(S, lay, u)
    card(S, (90, 860, 740, 1050), "Context helps", "read charts fairly", u=(lt - 1.0) / 0.35, title_size=50)

SCENES = [
    (0.0, 4.05, ill(the_quote, "surprised")),
    (4.05, 6.05, the_mistake),
    (6.05, 8.7, intro),
    (8.7, 11.7, ill(dont_stop, "concerned")),
    (11.7, 13.5, ill(doctor, "talk")),
    (13.5, 16.3, ill(health, "serious")),
    (16.3, 19.05, ill(signals, "think")),
    (19.05, 21.5, ill(prescribed, "confident")),
    (21.5, 23.2, ill(the_list, "warm")),
    (23.2, 25.9, ill(tell_examiner, "talk")),
    (25.9, 28.0, ill(see_it, "smile")),
    (28.0, 30.7, ill(context, "confident")),
    (30.7, TOTAL, cta),
]
CAPS = [
    (0.0, 2.2, "\"I'll skip my blood pressure pills tomorrow,"),
    (2.2, 4.05, "so they don't mess up the polygraph.\""),
    (4.05, 6.05, "That's the one mistake."),
    (6.05, 8.7, "Hi, I'm Sam, your polygraph guide."),
    (8.7, 11.7, "Never stop or change your medication for a polygraph"),
    (11.7, 13.5, "without talking to your doctor."),
    (13.5, 16.3, "Stopping a medicine suddenly can affect your health,"),
    (16.3, 19.05, "and the very signals the polygraph records."),
    (19.05, 21.5, "Instead: take it as prescribed."),
    (21.5, 23.2, "Bring a list of what you take."),
    (23.2, 25.9, "And tell the examiner in the pre-test interview."),
    (25.9, 28.0, "Examiners see this all the time."),
    (28.0, 30.7, "That context helps them read your charts fairly."),
    (30.7, TOTAL, "Want the full guide? Link in bio."),
]
