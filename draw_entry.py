# draw_entry.py — draws entry.png for make.fun bounty news-image-20261205 (v2).
# A flat newspaper front page, drawn with PIL (no copied artwork, no photos).
# 32 stories, all first reported on Sat 5 Dec 2026 (any time zone) or on the
# day itself, verified from major outlets by 09:15 WIB, 5 Dec 2026.
# Run: python3 draw_entry.py  ->  writes entry.png (1024x1024) next to this file.

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (245, 241, 232)
NAVY = (21, 34, 56)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
INK = (26, 26, 26)
GREY = (90, 90, 90)
MUTED = (70, 70, 70)
RED = (178, 34, 34)
TEAL = (15, 118, 110)
SLATE = (51, 65, 145)
PLUM = (122, 63, 120)
GREEN = (34, 120, 60)
ORANGE = (180, 90, 10)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
BOLD = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", s)
REG = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def spaced_text(x, y, text, font, fill, spacing=3, anchor="la"):
    if anchor == "ma":
        total = sum(d.textlength(ch, font=font) + spacing for ch in text) - spacing
        x = x - total / 2
    cx = x
    for ch in text:
        d.text((cx, y), ch, font=font, fill=fill)
        cx += d.textlength(ch, font=font) + spacing


def rrect(box, radius, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def fit_line(text, max_w, start_size, bold=True, min_size=12):
    """Largest font size (down to min_size) that fits text on one line."""
    size = start_size
    while size > min_size:
        f = BOLD(size) if bold else REG(size)
        if d.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    f = BOLD(min_size) if bold else REG(min_size)
    while d.textlength(text + "…", font=f) > max_w and len(text) > 4:
        text = text[:-1]
    return f, text


# ---------------------------------------------------------------- masthead
rrect([16, 12, 1008, 120], 12, fill=NAVY)
spaced_text(512, 24, "THE WORLD TODAY", BOLD(22), GOLD, spacing=6, anchor="ma")
d.text((512, 48), "SATURDAY, 5 DECEMBER 2026", font=BOLD(44), fill=WHITE, anchor="ma")
d.line([60, 100, 964, 100], fill=GOLD, width=2)
d.text((512, 104), "32 STORIES  ·  7 REGIONS  ·  ONE DAY  —  WORLD SOIL DAY  ·  INTERNATIONAL VOLUNTEER DAY",
       font=REG(14), fill=(200, 205, 215), anchor="ma")

# ---------------------------------------------------------------- lead: stories 01-02
LEADS = [
    ("01  ·  LEAD — UNITED STATES", RED,
     "Firing squad at Fort Hood today",
     "Nidal Hasan, 1 p.m. CT — first U.S. military execution since 1961. "
     "Supreme Court refused a final stay."),
    ("02  ·  MIDDLE EAST", TEAL,
     "F-16 down near Strait of Hormuz",
     "Pilot rescued by a U.S. drone boat; Trump says he is in “great shape”. "
     "Cause unknown."),
]
for i, (tag, color, head, body) in enumerate(LEADS):
    x = 16 + i * 502
    rrect([x, 130, x + 488, 228], 12, fill=WHITE)
    d.rectangle([x, 142, x + 6, 216], fill=color)
    d.text((x + 20, 140), tag, font=BOLD(15), fill=color)
    d.text((x + 20, 162), head, font=BOLD(24), fill=INK)
    for j, line in enumerate(wrap(body, REG(16), 448)):
        d.text((x + 20, 190 + j * 20), line, font=REG(16), fill=MUTED)

# ---------------------------------------------------------------- section bar
d.text((512, 238), "THE DAY IN 30 MORE STORIES  ·  03 — 32",
       font=BOLD(16), fill=NAVY, anchor="ma")

# ---------------------------------------------------------------- grid: stories 03-32
# (number, region, colour, headline, descriptor)
STORIES = [
    ("03", "US", RED, "Bolton jailed for six months",
     "Ex-Trump adviser sentenced over classified material; prison by 8 Feb."),
    ("04", "US", RED, "U.S. jobs stall in November",
     "Payrolls fell 6,000 vs ~90,000 expected; jobless rate eased to 4.0%."),
    ("05", "US", RED, "Democrats reach 260 House seats",
     "Most since 1990 after Jake Johnson wins a Minnesota recount."),
    ("06", "US", RED, "Trump pardons Billie Holiday",
     "Posthumous pardon for her 1947 drug conviction."),
    ("07", "EUROPE", SLATE, "Germany summons Russian envoy",
     "After a drone attack damaged Germany’s embassy in Kyiv."),
    ("08", "EUROPE", SLATE, "Five die in Russian nuclear blast",
     "Explosion at a nuclear weapons research facility; cause unclear."),
    ("09", "EUROPE", SLATE, "UK, France dismiss “leaders’ call”",
     "Say Russia’s claimed Burnham–Macron call is a crude forgery."),
    ("10", "EUROPE", SLATE, "King Charles unveils AI principles",
     "King and tech leaders set out principles on AI’s existential risks."),
    ("11", "EUROPE", SLATE, "Macron: hire young despite AI",
     "French president urges firms not to cut young recruitment."),
    ("12", "AFRICA", GREEN, "Migrants die off Tunisia",
     "At least 23 African migrants die after their boat sinks."),
    ("13", "AFRICA", GREEN, "UN seeks $2.8bn for Horn of Africa",
     "Appeal to tackle hunger and famine risk in the region."),
    ("14", "ASIA", TEAL, "Hostages seized at copper mine",
     "Militants raid Barrick’s Reko Diq camp in Balochistan, Pakistan."),
    ("15", "ASIA", TEAL, "Papua unrest toll reaches 62",
     "Police say 62 dead, 69 hurt and 11,000+ displaced in Indonesia."),
    ("16", "ASIA", TEAL, "India passes women’s quota bill",
     "Parliament clears 33% women’s reservation and delimitation."),
    ("17", "ASIA", TEAL, "Kim Jong Un ends China visit",
     "North Korean leader concludes talks with Xi Jinping in Beijing."),
    ("18", "MARKETS", GOLD, "Bitcoin falls below $50,000",
     "First time since Aug 2024; down over 60% from its peak."),
    ("19", "MARKETS", GOLD, "Nvidia delays quarterly filing",
     "Board probes CEO Huang and export-control practices."),
    ("20", "TECH", PLUM, "Trump backs Nvidia’s Huang",
     "President defends the CEO a day after his Senate grilling."),
    ("21", "TECH", PLUM, "China hackers used AI on U.S.",
     "NYT: China-linked hackers used AI to breach U.S. agencies."),
    ("22", "TECH", PLUM, "OpenAI revenue growth stalls",
     "AI stocks fall globally as growth slows, reports say."),
    ("23", "TECH", PLUM, "Tesla FSD launches in China",
     "Full Self-Driving arrives as a Level 2 driver-assistance system."),
    ("24", "MARKETS", GOLD, "India raises key rate to 6%",
     "Central bank lifts rate by 50 basis points."),
    ("25", "SCIENCE", ORANGE, "El Niño may last into 2027",
     "WMO warns of prolonged El Niño, with heat and flood risk."),
    ("26", "SPORT", ORANGE, "Chess: Sindarov leads Gukesh",
     "5½–3½ after Game 9 ends in a 41-move draw."),
    ("27", "SPORT", ORANGE, "Cricket final: Andhra v Baroda",
     "Both reach the Syed Mushtaq Ali Trophy final."),
    ("28", "SPORT", ORANGE, "Swimming: five world records",
     "Beijing day four lifts the championships’ total to 23."),
    ("29", "EUROPE", SLATE, "Russell Brand appeals conviction",
     "Appeals his rape and sexual assault conviction and sentence."),
    ("30", "ASIA", TEAL, "U.S. sets new Okinawa base rules",
     "New off-base rules after the Okinawa murder case."),
    ("31", "MIDEAST", TEAL, "Gaza floods hit tent camps",
     "Rain floods 2,800+ shelters; a boy, 5, drowned."),
    ("32", "MIDEAST", TEAL, "Grenade injures soldiers in Lebanon",
     "Three soldiers hurt amid Hezbollah protests."),
]

ROW_H = 47
TOP = 264
for idx, (num, region, color, head, body) in enumerate(STORIES):
    col = idx // 15
    row = idx % 15
    x = 16 + col * 502
    y = TOP + row * ROW_H
    rrect([x, y, x + 488, y + 43], 8, fill=WHITE)
    d.rectangle([x, y + 6, x + 5, y + 37], fill=color)
    # headline line: number (coloured) + headline
    num_f = BOLD(17)
    d.text((x + 14, y + 5), num, font=num_f, fill=color)
    num_w = d.textlength(num, font=num_f)
    head_text = head
    head_f = fit_line(head_text, 488 - 14 - num_w - 12, 17, bold=True)
    if isinstance(head_f, tuple):
        head_f, head_text = head_f
    d.text((x + 14 + num_w + 8, y + 5), head_text, font=head_f, fill=INK)
    # descriptor line: region tag (coloured) + descriptor
    desc = f"{region} · {body}"
    desc_f = fit_line(desc, 488 - 28, 13, bold=False)
    if isinstance(desc_f, tuple):
        desc_f, desc = desc_f
    d.text((x + 14, y + 26), desc, font=desc_f, fill=MUTED)

# ---------------------------------------------------------------- footer
d.text((512, 976),
       "Sources: Reuters · BBC · Associated Press · Wall Street Journal · The Guardian · NYT · BLS · Chess.com · Cricbuzz · World Aquatics",
       font=REG(13), fill=GREY, anchor="ma")
d.text((512, 994),
       "All stories first reported on Saturday 5 December 2026 (any time zone)  ·  Built 09:15 WIB, 5 December 2026",
       font=REG(13), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
