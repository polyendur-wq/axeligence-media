"""short-19: Quick quiz, CI or full-scope polygraph: which one asks about drug use? (QUIZ, direct-question opening)
First video with the 3 Dec expression fix (talking mouth shaped by the expression; brows/eyes carry it)."""
import math
from PIL import Image, ImageDraw
from sam5 import *
from s15 import speech, chip
from s17 import ill, intro, cta

VOICE = "v19.raw"; TOTAL = 40.0  # voice 38.48 s + 1.5 s hold (re-rendered 11 Dec, end-clipping fix)
DARK = (22, 33, 58)

def scope_card(S, x, y, title, sub, col, u, w=440, h=300):
    if u <= 0: return
    u = ease(u); lay = Image.new("RGBA", S.size, (0, 0, 0, 0)); g = ImageDraw.Draw(lay); dy = 30 * (1 - u)
    g.rounded_rectangle((x, y + dy, x + w, y + h + dy), radius=30, fill=col + (255,))
    g.rounded_rectangle((x + 30, y - 26 + dy, x + 180, y + 20 + dy), radius=14, fill=col + (255,))  # folder tab
    g.text((x + w / 2, y + 90 + dy), title, font=F("ExtraBold", 72), fill=WHITE, anchor="ma")
    g.text((x + w / 2, y + 190 + dy), sub, font=F("SemiBold", 36), fill=(226, 232, 240), anchor="ma")
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * u))); S.alpha_composite(lay)

def hook(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    pill(S, 540, 40, "QUICK QUIZ", bg=AMBER, fg=INK, size=64, u=0.6 + lt / 0.3)
    d = ImageDraw.Draw(S)
    d.text((540, 200), "Which one asks", font=F("ExtraBold", 76), fill=WHITE, anchor="ma")
    d.text((540, 290), "about drug use?", font=F("ExtraBold", 76), fill=AMBER, anchor="ma")
    scope_card(S, 60, 520, "CI", "polygraph", BLUE, 0.5 + lt / 0.3)
    scope_card(S, 580, 520, "FULL", "scope polygraph", (124, 58, 237), (lt - 1.5) / 0.3)
    if lt > 2.2:
        d = ImageDraw.Draw(S); d.text((540, 690), "or", font=F("ExtraBold", 54), fill=MUTED, anchor="mm")

def which(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    d.text((540, 120), "US security clearance", font=F("ExtraBold", 58), fill=WHITE, anchor="ma")
    pill(S, 540, 210, "TS/SCI with polygraph", bg=WHITE, fg=INK, size=48, u=lt / 0.3)
    # a pill bottle icon in the middle with a big "?"
    cx, cy = 540, 720
    d = ImageDraw.Draw(S)
    d.rounded_rectangle((cx - 120, cy - 150, cx + 120, cy + 190), radius=40, fill=(251, 191, 36))
    d.rounded_rectangle((cx - 140, cy - 220, cx + 140, cy - 140), radius=20, fill=(248, 250, 252))
    d.rounded_rectangle((cx - 90, cy - 40, cx + 90, cy + 90), radius=14, fill=(255, 251, 235))
    d.text((cx, cy + 25), "Rx", font=F("ExtraBold", 70), fill=INK, anchor="mm")
    if lt > 0.8:
        u = pop(min(1, (lt - 0.8) / 0.4)); f = F("ExtraBold", int(200 * u))
        d.text((cx + 250, cy - 120), "?", font=f, fill=AMBER, anchor="mm")
        d.text((cx - 250, cy - 120), "?", font=f, fill=AMBER, anchor="mm")
    card(S, (110, 1000, 970, 1170), "CI or full scope?", None, u=(lt - 1.6) / 0.35, title_size=60)

OPTS = [("A", "The CI polygraph"), ("B", "The full scope"), ("C", "Both")]
def opts(S, lt, times, reveal=None):
    for k, (L_, txt) in enumerate(OPTS):
        u = (lt - times[k]) / 0.3
        if u <= 0: continue
        y = 300 + k * 200; col = BLUE
        if reveal is not None and lt > reveal: col = GREEN if L_ == "B" else (100, 116, 139)
        chip(S, 80, y, L_, txt, u, col=col)
        if reveal is not None and lt > reveal:
            badge(ImageDraw.Draw(S), 920, y + 60, L_ == "B", r=40)

def options(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    pill(S, 540, 60, "GUESS NOW", bg=AMBER, fg=INK, size=60, u=lt / 0.3)
    opts(S, lt, [0.1, 2.4, 4.2])

def comment(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    pill(S, 540, 60, "GUESS NOW", bg=AMBER, fg=INK, size=60, u=1)
    opts(S, 10, [0, 0, 0])
    # a comment bubble with the letters
    u = ease(lt / 0.35)
    if u > 0:
        lay = Image.new("RGBA", S.size, (0, 0, 0, 0)); g = ImageDraw.Draw(lay); dy = 30 * (1 - u)
        g.rounded_rectangle((120, 790 + dy, 900, 960 + dy), radius=50, fill=(255, 255, 255, 255))
        g.polygon([(210, 950 + dy), (290, 950 + dy), (190, 1020 + dy)], fill=(255, 255, 255, 255))
        g.text((510, 875 + dy), "Comment A, B or C", font=F("ExtraBold", 62), fill=INK + (255,), anchor="mm")
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * u))); S.alpha_composite(lay)

def answer(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    pill(S, 540, 60, "THE ANSWER", bg=GREEN, size=60, u=lt / 0.3)
    opts(S, lt + 10, [0, 0, 0], reveal=10 + 1.3)
    stamp(S, "B: FULL SCOPE", 470, 880, GREEN, (lt - 1.4) / 0.4, ang=-6, size=76)

def shield(d, cx, cy, r, col=BLUE):
    d.polygon([(cx, cy - r), (cx + r * .85, cy - r * .65), (cx + r * .75, cy + r * .35), (cx, cy + r), (cx - r * .75, cy + r * .35), (cx - r * .85, cy - r * .65)], fill=col)

def ci_name(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(15, 23, 42))
    shield(d, 540, 470, 260)
    d.text((540, 450), "CI", font=F("ExtraBold", 190), fill=WHITE, anchor="mm")
    card(S, (90, 880, 990, 1060), "= Counterintelligence", None, u=(lt - 0.6) / 0.35, title_size=60)

def icon_spy(d, x, y):  # magnifying glass
    d.ellipse((x - 34, y - 34, x + 14, y + 14), outline=BLUE, width=10); d.line([(x + 8, y + 8), (x + 36, y + 36)], fill=BLUE, width=12)
def icon_gear(d, x, y):
    for k in range(8):
        a = k / 8 * 2 * math.pi; d.line([(x, y), (x + 42 * math.cos(a), y + 42 * math.sin(a))], fill=(100, 116, 139), width=14)
    d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=(100, 116, 139)); d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=WHITE)
def icon_doc(d, x, y):
    d.rounded_rectangle((x - 30, y - 40, x + 30, y + 40), radius=8, fill=(239, 68, 68)); d.text((x, y), "S", font=F("ExtraBold", 40), fill=WHITE, anchor="mm")
def icon_globe(d, x, y):
    d.ellipse((x - 40, y - 40, x + 40, y + 40), fill=(56, 189, 248)); d.arc((x - 18, y - 40, x + 18, y + 40), 0, 360, fill=WHITE, width=5)
    d.line([(x - 40, y), (x + 40, y)], fill=WHITE, width=5)

def ci_list(items, head_):
    def f(S, t, lt):
        d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(15, 23, 42))
        pill(S, 540, 60, head_, bg=BLUE, size=54, u=lt / 0.3)
        for k, (txt, ic, t0) in enumerate(items):
            card(S, (110, 300 + k * 260, 970, 500 + k * 260), txt, None, u=(lt - t0) / 0.3, icon=ic, title_size=60)
    return f
ci_a = ci_list([("Spying", icon_spy, 1.9), ("Sabotage", icon_gear, 2.6)], "CI: NATIONAL SECURITY")
ci_b = ci_list([("Leaking secrets", icon_doc, 0.0), ("Foreign contacts", icon_globe, 1.2)], "CI: NATIONAL SECURITY")

def full_plus(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(30, 27, 75))
    pill(S, 540, 60, "FULL SCOPE", bg=(124, 58, 237), size=60, u=lt / 0.3)
    scope_card(S, 300, 300, "CI", "same questions", BLUE, (lt - 0.3) / 0.3, w=480, h=280)
    if lt > 1.4:
        d = ImageDraw.Draw(S); u = pop(min(1, (lt - 1.4) / 0.4))
        d.text((540, 820), "+", font=F("ExtraBold", int(220 * u)), fill=AMBER, anchor="mm")

def lifestyle(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=(30, 27, 75))
    pill(S, 540, 60, "+ LIFESTYLE TOPICS", bg=AMBER, fg=INK, size=56, u=lt / 0.3)
    card(S, (110, 330, 970, 530), "Serious crime", None, u=(lt - 1.6) / 0.3, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=60)
    card(S, (110, 590, 970, 790), "Drug use", None, u=(lt - 2.5) / 0.3, icon=lambda dd, x, y: badge(dd, x, y, True), title_size=60)

def agencies(S, t, lt):
    d = ImageDraw.Draw(S); d.rectangle((0, 0, W, 1260), fill=DARK)
    for k, t0 in enumerate((0.0, 0.3, 0.6)):
        u = ease((lt - t0) / 0.3)
        if u <= 0: continue
        x = 90 + k * 310; y = 300 + 30 * (1 - u)
        d.polygon([(x, y + 90), (x + 130, y), (x + 260, y + 90)], fill=(148, 163, 184))
        d.rectangle((x + 10, y + 90, x + 250, y + 120), fill=(148, 163, 184))
        for c in range(4): d.rectangle((x + 30 + c * 58, y + 130, x + 58 + c * 58, y + 330), fill=(203, 213, 225))
        d.rectangle((x, y + 340, x + 260, y + 380), fill=(148, 163, 184))
    card(S, (90, 820, 990, 1000), "Exact topics can", "vary by agency", u=(lt - 0.5) / 0.35, title_size=56)

SCENES = [
    (0.0, 3.0, ill(hook, "think")),
    (3.0, 6.9, ill(which, "surprised")),
    (6.9, 9.7, intro),
    (9.7, 14.6, ill(options, "think")),
    (14.6, 16.5, ill(comment, "warm")),
    (16.5, 19.4, ill(answer, "confident")),
    (19.4, 22.0, ill(ci_name, "talk")),
    (22.0, 25.45, ill(ci_a, "serious")),
    (25.45, 28.45, ill(ci_b, "concerned")),
    (28.45, 30.85, ill(full_plus, "talk")),
    (30.85, 34.25, ill(lifestyle, "confident")),
    (34.25, 36.45, ill(agencies, "serious")),
    (36.45, TOTAL, cta),
]
CAPS = [
    (0.0, 1.1, "Quick quiz."),
    (1.1, 4.7, "CI polygraph, or full-scope polygraph:"),
    (4.7, 6.9, "which one asks about drug use?"),
    (6.9, 9.7, "Hi, I'm Sam, your polygraph guide."),
    (9.7, 12.0, "A: the CI polygraph."),
    (12.0, 13.9, "B: the full scope."),
    (13.9, 15.3, "C: both."),
    (15.3, 16.5, "Comment your letter."),
    (16.5, 19.4, "The answer... B, the full scope."),
    (19.4, 22.0, "CI is short for counterintelligence."),
    (22.0, 25.45, "It sticks to national security: spying, sabotage,"),
    (25.45, 28.45, "leaking secrets, and unreported foreign contacts."),
    (28.45, 30.85, "Full scope asks those questions too,"),
    (30.85, 34.25, "plus lifestyle topics, like serious crime and drug use."),
    (34.25, 36.45, "Exact topics can vary by agency."),
    (36.45, TOTAL, "Want the full guide? Link in bio."),
]
