"""Single stand-alone pictures for LinkedIn/Facebook posts (1080x1350). No swipe cues, no counters."""
from PIL import Image, ImageDraw
import make_short as m
from make_short import F, WHITE, ACCENT, BLUE, draw_mark
import look3 as L3
NAVY = (11, 19, 37); MUTED = (148, 163, 184); GREEN = (34, 197, 94); RED = (239, 68, 68); AMBER = (245, 177, 66); INK = (26, 26, 32)

def base(kicker, lines, sub, kbg=BLUE, kfg=WHITE):
    img = Image.new("RGBA", (1080, 1350), NAVY + (255,))
    g = Image.radial_gradient("L").resize((1400, 1400)).point(lambda v: int(90 * max(0, 1 - v / 128) ** 1.5))
    img.paste(Image.new("RGBA", (1400, 1400), BLUE + (255,)), (-300, -500), g)
    d = ImageDraw.Draw(img)
    draw_mark(img, 70, 70, 64); d.text((152, 80), "Axeligence", font=F("ExtraBold", 42), fill=WHITE)
    f = F("ExtraBold", 40); tw = f.getlength(kicker)
    d.rounded_rectangle((70, 190, 70 + tw + 56, 262), radius=36, fill=kbg); d.text((98, 203), kicker, font=f, fill=kfg)
    y = 300
    for i, ln in enumerate(lines):
        d.text((66, y), ln, font=F("ExtraBold", 96), fill=ACCENT if i == len(lines) - 1 else WHITE); y += 108
    d.text((70, y + 20), sub, font=F("SemiBold", 44), fill=(241, 245, 249))
    d.rectangle((0, 1240, 1080, 1350), fill=(8, 13, 26))
    d.text((70, 1272), "Full guide: axeligence.com", font=F("Bold", 40), fill=ACCENT)
    d.text((1010, 1280), "1-on-1 polygraph preparation", font=F("Medium", 28), fill=MUTED, anchor="ra")
    return img, y + 110

def badge(d, cx, cy, ok, r=34):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GREEN if ok else RED)
    if ok: d.line([(cx - r * .45, cy), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .35)], fill=WHITE, width=int(r * .28), joint="curve")
    else:
        for sg in (1, -1): d.line([(cx - r * .4, cy - sg * r * .4), (cx + r * .4, cy + sg * r * .4)], fill=WHITE, width=int(r * .28))

def p12():
    img, y = base("POLICE POLYGRAPH", ["3 things", "applicants hear,", "checked"], "Myth, and what's closer to the truth")
    d = ImageDraw.Draw(img)
    for k, (myth, fact) in enumerate([("\"They'll ask about your whole life\"", "Questions follow your application"),
                                      ("\"Any admission means you're out\"", "Each department sets its own rules"),
                                      ("\"Nervous people fail\"", "Examiners expect nerves")]):
        yy = y + k * 160
        d.rounded_rectangle((70, yy, 1010, yy + 140), radius=26, fill=(23, 34, 60))
        badge(d, 125, yy + 42, False, 24); d.text((165, yy + 22), myth, font=F("SemiBold", 34), fill=MUTED)
        badge(d, 125, yy + 98, True, 24); d.text((165, yy + 78), fact, font=F("ExtraBold", 38), fill=WHITE)
    img.convert("RGB").save("post-w05p12-police-myths.jpg", quality=92)

def p13():
    img, y = base("CHECKLIST", ["Before the", "sensors", "go on"], "5 things for the pre-test interview", kbg=GREEN, kfg=INK)
    d = ImageDraw.Draw(img)
    items = ["Bring your medication list", "Mention health, sleep, stress", "Ask about any unclear word", "Say it now, not \"too small\"", "Ask how you'll get the result"]
    for k, it in enumerate(items):
        yy = y + k * 94
        d.rounded_rectangle((70, yy, 130, yy + 60), radius=12, outline=ACCENT, width=6)
        d.line([(84, yy + 30), (98, yy + 44), (118, yy + 16)], fill=GREEN, width=8, joint="curve")
        d.text((160, yy + 6), it, font=F("Bold", 42), fill=WHITE)
    img.convert("RGB").save("post-w05p13-checklist.jpg", quality=92)

def p14():
    img, y = base("TS/SCI WITH POLYGRAPH", ["Which", "polygraph", "is yours?"], "Two common scopes (US security clearance)")
    d = ImageDraw.Draw(img)
    for k, (title, body, col) in enumerate([("CI scope", ["Espionage, sabotage, unauthorized", "disclosure, foreign contacts"], BLUE),
                                            ("Full scope", ["The CI questions plus lifestyle:", "serious crime, drug use"], (124, 58, 237))]):
        yy = y + k * 220
        d.rounded_rectangle((70, yy, 1010, yy + 195), radius=26, fill=(23, 34, 60))
        d.rounded_rectangle((70, yy, 90, yy + 195), radius=8, fill=col)
        d.text((120, yy + 22), title, font=F("ExtraBold", 50), fill=WHITE)
        for j, ln in enumerate(body): d.text((120, yy + 92 + j * 46), ln, font=F("SemiBold", 36), fill=(203, 213, 225))
    img.convert("RGB").save("post-w06p14-clearance-scopes.jpg", quality=92)

def p15():
    img, y = base("CBP POLYGRAPH", ["About", "four hours"], "CBP's average for the whole exam", kbg=AMBER, kfg=INK)
    d = ImageDraw.Draw(img)
    yy = y + 40
    d.text((70, yy), "Where the time goes", font=F("Bold", 40), fill=MUTED)
    d.rounded_rectangle((70, yy + 70, 700, yy + 170), radius=20, fill=GREEN)
    d.rounded_rectangle((715, yy + 70, 1010, yy + 170), radius=20, fill=ACCENT)
    d.text((100, yy + 98), "Talking", font=F("ExtraBold", 46), fill=INK)
    d.text((740, yy + 98), "Sensors", font=F("ExtraBold", 46), fill=INK)
    d.text((70, yy + 210), "Most of it is the pre-test interview,", font=F("SemiBold", 40), fill=WHITE)
    d.text((70, yy + 262), "where every question is gone over with you.", font=F("SemiBold", 40), fill=WHITE)
    img.convert("RGB").save("post-w06p15-cbp-four-hours.jpg", quality=92)

def p17():
    img, y = base("AFTER A FAILED POLYGRAPH", ["\"It's over.\"", "Not always."], "What often helps, calmly and in writing", kbg=AMBER, kfg=INK)
    d = ImageDraw.Draw(img)
    for k, it in enumerate(["Ask for the result and reasons in writing", "Ask about a review, appeal or retest", "Note the deadline", "Write down what happened, today"]):
        yy = y + k * 118
        d.rounded_rectangle((70, yy, 1010, yy + 100), radius=24, fill=(23, 34, 60))
        badge(d, 125, yy + 50, True, 26); d.text((170, yy + 26), it, font=F("Bold", 40), fill=WHITE)
    img.convert("RGB").save("post-w07p17-failed-not-over.jpg", quality=92)

def p18():
    img, y = base("HONEST PEOPLE, READ THIS", ["\"Just tell", "the truth.\"", "Half true."], "Honest is the only way. Prepared helps too.", kbg=AMBER, kfg=INK)
    d = ImageDraw.Draw(img)
    for k, it in enumerate(["Sleep, eat, take your medication", "Ask what each question covers", "Mention it now, not \"too small\""]):
        yy = y + k * 118
        d.rounded_rectangle((70, yy, 1010, yy + 100), radius=24, fill=(23, 34, 60))
        badge(d, 125, yy + 50, True, 26); d.text((170, yy + 26), it, font=F("Bold", 40), fill=WHITE)
    img.convert("RGB").save("post-w08p18-truth-half.jpg", quality=92)

def p19():
    img, y = base("THE POLYGRAPH INTERVIEW", ["\"Say little.\"", "\"Say it all.\"", "Neither."], "What actually helps", kbg=BLUE)
    d = ImageDraw.Draw(img)
    for k, (ok, it) in enumerate([(False, "Saying as little as possible"), (False, "Your whole life story"), (True, "Each question, honestly and fully"), (True, "Not sure? Ask, don't guess")]):
        yy = y + k * 110
        d.rounded_rectangle((70, yy, 1010, yy + 94), radius=24, fill=(23, 34, 60))
        badge(d, 125, yy + 47, ok, 26); d.text((170, yy + 24), it, font=F("Bold", 40), fill=WHITE if ok else MUTED)
    img.convert("RGB").save("post-w08p19-interview.jpg", quality=92)

def p20():
    img, y = base("NERVOUS BEFORE A POLYGRAPH?", ["Nervous", "is normal."], "Examiners expect it. Here's what helps.", kbg=AMBER, kfg=INK)
    d = ImageDraw.Draw(img)
    for k, (ok, it) in enumerate([(False, "Forcing yourself calm"), (True, "Breathe normally, sit as asked"), (True, "Say you're nervous, in the interview"), (True, "Sleep, eat, take your medication")]):
        yy = y + k * 110
        d.rounded_rectangle((70, yy, 1010, yy + 94), radius=24, fill=(23, 34, 60))
        badge(d, 125, yy + 47, ok, 26); d.text((170, yy + 24), it, font=F("Bold", 40), fill=WHITE if ok else MUTED)
    img.convert("RGB").save("post-w09p20-nerves-normal.jpg", quality=92)

def p21():
    img, y = base("THE POLYGRAPH, IN TIME", ["Two to", "four hours."], "Many exams do. Most of it is talking.", kbg=BLUE)
    d = ImageDraw.Draw(img)
    yy = y + 30
    d.text((70, yy), "Where the time goes", font=F("Bold", 40), fill=MUTED)
    d.rounded_rectangle((70, yy + 70, 780, yy + 170), radius=20, fill=GREEN)
    d.rounded_rectangle((795, yy + 70, 1010, yy + 170), radius=20, fill=ACCENT)
    d.text((100, yy + 98), "The interview", font=F("ExtraBold", 46), fill=INK)
    d.text((815, yy + 98), "Charts", font=F("ExtraBold", 46), fill=INK)
    d.text((70, yy + 210), "Come rested, leave time after,", font=F("SemiBold", 40), fill=WHITE)
    d.text((70, yy + 262), "and ask what each question covers.", font=F("SemiBold", 40), fill=WHITE)
    img.convert("RGB").save("post-w09p21-two-to-four-hours.jpg", quality=92)

if __name__ == "__main__":
    import sys
    if "old" in sys.argv: p12(); p13(); p14(); p15(); p17(); p18(); p19()
    p20(); p21()
