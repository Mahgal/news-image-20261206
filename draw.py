#!/usr/bin/env python3
"""Render assets/entry.png: Sunday 6 December 2026 in one image.

Build-time only (Pillow); the shipped program is main.py. News cutoff is
01:12 UTC on 6 Dec 2026: later Sunday fixtures are worded as fixtures,
and the one market figure is the 01:07 UTC snapshot.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets" / "entry.png"
SIZE = 1024

PAPER = (248, 245, 239)
INK = (24, 24, 28)
FAINT = (98, 94, 86)
NAVY = (13, 41, 66)
NAVY_INK = (238, 243, 248)
GOLD = (232, 178, 84)
CARD = (255, 255, 255)
EDGE = (198, 190, 172)
SAFFRON = (196, 110, 10)
RED = (176, 32, 38)
FINN_BLUE = (20, 92, 164)
NIGHT = (26, 30, 40)
NIGHT_INK = (238, 240, 244)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def face(path, size):
    return ImageFont.truetype(path, size)


def lines_for(draw, text, fnt, width):
    words = text.split()
    rows, row = [], ""
    for word in words:
        probe = word if not row else f"{row} {word}"
        if draw.textlength(probe, font=fnt) <= width:
            row = probe
        else:
            rows.append(row)
            row = word
    if row:
        rows.append(row)
    return rows


def paragraph(draw, x, y, text, fnt, fill, width, step):
    for row in lines_for(draw, text, fnt, width):
        draw.text((x, y), row, font=fnt, fill=fill)
        y += step
    return y


def label(draw, x, y, text, fill, size=20):
    draw.text((x, y), text, font=face(SANS_B, size), fill=fill)


def chequer(draw, box):
    x0, y0, x1, y1 = box
    cols, rows = 6, 4
    cw = (x1 - x0) // cols
    ch = (y1 - y0) // rows
    for r in range(rows):
        for c in range(cols):
            shade = NAVY_INK if (r + c) % 2 == 0 else INK
            draw.rectangle([x0 + c * cw, y0 + r * ch, x0 + (c + 1) * cw,
                            y0 + (r + 1) * ch], fill=shade)
    draw.rectangle([x0, y0, x0 + cols * cw, y0 + rows * ch],
                   outline=GOLD, width=3)


def shield(draw, box):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    draw.polygon([(x0, y0), (x1, y0), (x1, y0 + 34), (cx, y1), (x0, y0 + 34)],
                 outline=SAFFRON, width=4)
    draw.ellipse([cx - 9, y0 + 16, cx + 9, y0 + 34], fill=SAFFRON)
    draw.line([(cx - 16, y0 + 44), (cx + 16, y0 + 44)], fill=SAFFRON, width=4)


def slide_chart(draw, box):
    x0, y0, x1, y1 = box
    draw.line([(x0, y0), (x0, y1), (x1, y1)], fill=FAINT, width=3)
    pts = [(x0 + 6, y0 + 6), (x0 + 42, y0 + 20), (x0 + 74, y0 + 14),
           (x0 + 104, y0 + 38), (x1 - 8, y1 - 10)]
    draw.line(pts, fill=RED, width=6, joint="curve")
    for px, py in pts:
        draw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED)


def candle(draw, box):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    draw.ellipse([cx - 10, y0, cx + 10, y0 + 26], fill=GOLD)
    draw.rectangle([cx - 16, y0 + 30, cx + 16, y1], fill=FINN_BLUE)
    draw.line([(cx, y0 + 24), (cx, y0 + 32)], fill=INK, width=3)


def chessboard(draw, box):
    x0, y0, x1, y1 = box
    cell = (x1 - x0) // 4
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                draw.rectangle([x0 + c * cell, y0 + r * cell,
                                x0 + (c + 1) * cell, y0 + (r + 1) * cell],
                               fill=(224, 218, 200))
    draw.rectangle([x0, y0, x1, y1], outline=(224, 218, 200), width=2)


def football(draw, box):
    x0, y0, x1, y1 = box
    draw.ellipse([x0, y0 + 12, x1, y1 - 12], outline=GOLD, width=4)
    mid = (y0 + y1) // 2
    draw.line([(x0 + 26, mid), (x1 - 26, mid)], fill=GOLD, width=3)
    for i in range(4):
        tx = x0 + 40 + i * 14
        draw.line([(tx, mid - 6), (tx, mid + 6)], fill=GOLD, width=3)


def render():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    d = ImageDraw.Draw(img)
    m = 44
    right = SIZE - m
    inner = SIZE - 2 * m

    # Masthead
    label(d, m, 32, "THE WORLD IN ONE DAY  ·  SUNDAY EDITION", FAINT, 23)
    d.text((m, 62), "Sunday 6 December 2026", font=face(SERIF_B, 58), fill=INK)
    d.text((m, 132), "The day's world news in one image  ·  compiled 01:12 UTC",
           font=face(SANS, 22), fill=FAINT)
    d.rectangle([m, 168, right, 172], fill=INK)

    # Lead: the Abu Dhabi finale
    top, base = 186, 466
    d.rectangle([m, top, right, base], fill=NAVY)
    d.rectangle([m, top, right, top + 8], fill=GOLD)
    label(d, m + 28, top + 24, "SPORT  ·  ABU DHABI  ·  RACE TODAY 13:00 UTC", GOLD)
    y = paragraph(d, m + 28, top + 56, "Finale day: Hadjar leads the grid",
                  face(SERIF_B, 48), NAVY_INK, 610, 56)
    paragraph(d, m + 28, y + 8,
              "58 laps at Yas Marina close the season. Hadjar starts ahead "
              "of champion Antonelli — F1's youngest front row. Red Bull "
              "and McLaren are level for third.",
              face(SANS, 24), NAVY_INK, 610, 31)
    chequer(d, (right - 216, top + 84, right - 44, top + 196))
    label(d, right - 216, top + 208, "YAS MARINA · 58 LAPS", GOLD, 18)

    # The day's clock
    clock_top, clock_base = 478, 534
    d.rectangle([m, clock_top, right, clock_base], fill=(238, 232, 218),
                outline=EDGE, width=2)
    label(d, m + 18, clock_top + 8, "TODAY IN UTC", FAINT, 17)
    stops = [("11:15", "Modi in Madurai"), ("13:00", "Abu Dhabi GP"),
             ("14:00", "Chess Game 10"), ("18:00", "NFL Sunday")]
    step = inner // 4
    for i, (when, what) in enumerate(stops):
        x = m + 18 + i * step
        d.text((x, clock_top + 28), when, font=face(SANS_B, 24), fill=INK)
        d.text((x + 78, clock_top + 31), what, font=face(SANS, 19), fill=INK)

    # Three story cards
    card_top, card_base = 546, 780
    gap = 16
    cw = (inner - 2 * gap) // 3
    stories = [
        ("ASIA  ·  INDIA", SAFFRON, shield, "Police chiefs' final day",
         "Modi joins the closing day, then heads to Madurai."),
        ("MARKETS  ·  CRYPTO", RED, slide_chart, "Bitcoin near $43,000",
         "About $43k at 01:07 UTC, down on the day."),
        ("EUROPE  ·  FINLAND", FINN_BLUE, candle, "Independence Day",
         "Torchlight procession and presidential reception headline it."),
    ]
    for i, (kick, accent, motif, head, body) in enumerate(stories):
        x0 = m + i * (cw + gap)
        x1 = x0 + cw
        d.rectangle([x0, card_top, x1, card_base], fill=CARD, outline=EDGE,
                    width=2)
        d.rectangle([x0, card_top, x1, card_top + 8], fill=accent)
        label(d, x0 + 18, card_top + 20, kick, accent, 19)
        motif(d, (x0 + 18, card_top + 50, x0 + 128, card_top + 104))
        y = paragraph(d, x0 + 18, card_top + 114, head, face(SERIF_B, 27),
                      INK, cw - 36, 31)
        paragraph(d, x0 + 18, y + 4, body, face(SANS, 20), INK, cw - 36, 24)

    # Bottom row: chess and the NFL slate
    low_top, low_base = 792, 932
    d.rectangle([m, low_top, right, low_base], fill=NIGHT)
    half = m + inner // 2
    label(d, m + 28, low_top + 18, "CHESS  ·  GENEVA", (168, 198, 224))
    chessboard(d, (m + 28, low_top + 50, m + 104, low_top + 126))
    y = paragraph(d, m + 122, low_top + 48, "Sindarov leads 5½–3½",
                  face(SERIF_B, 26), NIGHT_INK, inner // 2 - 158, 31)
    paragraph(d, m + 122, y + 2,
              "Game 10 at 14:00 UTC: Gukesh has White and needs a win.",
              face(SANS, 20), NIGHT_INK, inner // 2 - 158, 25)
    d.line([(half, low_top + 16), (half, low_base - 16)], fill=(92, 100, 114),
           width=2)
    label(d, half + 28, low_top + 18, "AMERICAS  ·  NFL", (168, 198, 224))
    football(d, (half + 28, low_top + 56, half + 128, low_top + 118))
    y = paragraph(d, half + 146, low_top + 48, "12 games on Sunday",
                  face(SERIF_B, 26), NIGHT_INK, inner // 2 - 182, 31)
    paragraph(d, half + 146, y + 2,
              "Bills at Patriots and Texans at Steelers headline.",
              face(SANS, 20), NIGHT_INK, inner // 2 - 182, 25)

    # Footer
    d.text((m, 940), "Sunday fixtures are shown as fixtures — results land "
           "through the day.", font=face(SANS, 21), fill=FAINT)
    d.text((m, 968), "Sources: Formula 1 · Sky Sports · PM India · Finnhub · "
           "Helsinki Police · Chess.com · NFL schedules",
           font=face(SANS, 18), fill=FAINT)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    render()
