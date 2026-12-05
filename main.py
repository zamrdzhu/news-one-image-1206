#!/usr/bin/env python3
"""THE SUNDAY PAGE -- one image summing up Sunday 6 December 2026.

A stdlib-only (plus Pillow) program that draws a single newspaper-style
page, 1024x1024 PNG, with one lead story and six smaller stories. Every
story names its news source and its true reporting date; stories from
4-5 December sit in a clearly labelled weekend band, and only events of
6 December itself sit under the TODAY banner. No network at run time:
all story text is embedded below. Output is byte-identical on every run.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/output/entry.png" if os.path.isdir("/output") else "entry.png"

# --- palette: newsprint on warm paper -------------------------------------
PAPER = (247, 243, 234)
INK = (24, 24, 22)
SOFT_INK = (74, 70, 62)
RULE = (24, 24, 22)
RED = (178, 34, 34)
CARD = (255, 255, 255)
CARD_LINE = (24, 24, 22)
MUTED = (120, 114, 102)
SKY = (178, 214, 235)
SEA = (46, 111, 148)
SAND = (232, 205, 150)


def font(name, size):
    """Pick the first available font file from a short preference list."""
    candidates = {
        "serif": [
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
            "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf",
        ],
        "serif_bold": [
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
            "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf",
        ],
        "serif_italic": [
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        ],
        "sans": [
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
        ],
        "sans_bold": [
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
        ],
    }
    for path in candidates[name]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


F_TITLE = font("serif_bold", 62)
F_DATE = font("sans_bold", 16)
F_SUB = font("sans", 15)
F_KICKER = font("sans_bold", 14)
F_LEAD_HEAD = font("serif_bold", 36)
F_LEAD_BODY = font("sans", 17)
F_HEAD = font("serif_bold", 19)
F_BODY = font("sans", 13)
F_SRC = font("sans_bold", 11)
F_LABEL = font("sans_bold", 15)
F_FOOT = font("sans", 11)
F_TAG = font("sans_bold", 12)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, fill=INK, leading=None):
    """Draw wrapped paragraph; returns y just below the last line."""
    x, y = xy
    lh = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def card(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=CARD_LINE, width=2)


# --- drawn scenes (flat vector-style illustrations, no photos) ------------

def scene_hormuz(draw, x, y, w, h):
    """Lead art: a jet over the strait, a small robot boat below."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.ellipse([x + w - 78, y + 12, x + w - 18, y + 72], fill=(255, 214, 130))
    draw.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=SEA)
    for i in range(4):
        wy = y + int(h * 0.68) + i * 16
        draw.arc([x + 8, wy - 8, x + w - 8, wy + 8], 0, 180, fill=(255, 255, 255), width=2)
    # distant tanker silhouette
    draw.rectangle([x + 18, y + int(h * 0.52), x + 118, y + int(h * 0.62)], fill=(60, 60, 58))
    draw.rectangle([x + 58, y + int(h * 0.44), x + 78, y + int(h * 0.52)], fill=(60, 60, 58))
    # jet silhouette: swept delta with tail fin
    jx, jy = x + int(w * 0.42), y + int(h * 0.30)
    draw.polygon([(jx, jy + 8), (jx + 96, jy), (jx + 100, jy + 6),
                  (jx + 62, jy + 12), (jx + 78, jy + 22), (jx + 58, jy + 20),
                  (jx + 18, jy + 16), (jx + 4, jy + 22), (jx - 2, jy + 12)],
                 fill=(40, 40, 38))
    # parachute + pilot dot under the jet
    draw.arc([jx + 150, jy + 34, jx + 196, jy + 66], 180, 360, fill=(178, 34, 34), width=3)
    draw.line([(jx + 150, jy + 52), (jx + 173, jy + 78)], fill=INK, width=2)
    draw.line([(jx + 196, jy + 52), (jx + 173, jy + 78)], fill=INK, width=2)
    draw.ellipse([jx + 168, jy + 78, jx + 178, jy + 88], fill=INK)
    # robot boat
    bx, by = x + int(w * 0.55), y + int(h * 0.74)
    draw.polygon([(bx, by), (bx + 84, by), (bx + 70, by + 16), (bx + 12, by + 16)],
                 fill=(255, 255, 255))
    draw.rectangle([bx + 34, by - 18, bx + 50, by], fill=(178, 34, 34))
    draw.line([(bx + 42, by - 18), (bx + 42, by - 34)], fill=INK, width=2)
    draw.ellipse([bx + 38, by - 40, bx + 46, by - 32], fill=INK)


def scene_gambia(draw, x, y, w, h):
    """A marble dropping into a painted ballot drum."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 232, 205))
    # drum
    dx, dy = x + int(w * 0.22), y + int(h * 0.42)
    dw, dh = int(w * 0.56), int(h * 0.48)
    draw.rectangle([dx, dy, dx + dw, dy + dh], fill=(0, 122, 61))
    draw.ellipse([dx, dy - 14, dx + dw, dy + 14], fill=(0, 150, 76))
    draw.ellipse([dx + 8, dy - 8, dx + dw - 8, dy + 8], fill=(20, 40, 24))
    draw.rectangle([dx, dy + dh - 12, dx + dw, dy + dh], fill=(255, 204, 0))
    # candidate photo square on the drum
    draw.rectangle([dx + int(dw * 0.36), dy + 18, dx + int(dw * 0.64), dy + 52],
                   fill=(247, 243, 234), outline=INK, width=2)
    draw.ellipse([dx + int(dw * 0.42), dy + 22, dx + int(dw * 0.58), dy + 40], fill=(120, 90, 60))
    # falling marble + motion dashes
    mx, my = x + int(w * 0.5), y + int(h * 0.10)
    draw.ellipse([mx - 9, my, mx + 9, my + 18], fill=(178, 34, 34))
    for i in range(3):
        draw.line([(mx - 14, my + 26 + i * 10), (mx + 14, my + 26 + i * 10)],
                  fill=MUTED, width=2)


def scene_modi(draw, x, y, w, h):
    """A lectern with microphones under a tricolour band."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    draw.rectangle([x, y, x + w, y + 16], fill=(255, 153, 51))
    draw.rectangle([x, y + 16, x + w, y + 32], fill=(255, 255, 255))
    draw.rectangle([x, y + 32, x + w, y + 48], fill=(19, 136, 8))
    # lectern
    lx, ly = x + int(w * 0.30), y + int(h * 0.52)
    draw.polygon([(lx, ly), (lx + int(w * 0.40), ly),
                  (lx + int(w * 0.34), y + h - 6), (lx + int(w * 0.06), y + h - 6)],
                 fill=(122, 72, 32))
    draw.rectangle([lx - 6, ly - 8, lx + int(w * 0.40) + 6, ly + 4], fill=(90, 52, 22))
    # microphones
    for mx in (lx + 26, lx + int(w * 0.40) - 26):
        draw.line([(mx, ly - 8), (mx - 8, ly - 34)], fill=INK, width=3)
        draw.ellipse([mx - 16, ly - 44, mx, ly - 28], fill=INK)
    # audience dots
    for i in range(7):
        cx = x + 16 + i * int((w - 32) / 6)
        draw.ellipse([cx, y + h - 22, cx + 12, y + h - 10], fill=(74, 70, 62))


def scene_henna(draw, x, y, w, h):
    """Henna motif: paisley petals on a terracotta ground."""
    draw.rectangle([x, y, x + w, y + h], fill=(196, 110, 58))
    cx, cy = x + w // 2, y + h // 2
    for r, col in ((40, (247, 243, 234)), (30, (232, 205, 150)), (20, (178, 34, 34))):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(247, 243, 234))
    for ang in range(0, 360, 45):
        import math
        px = cx + int(56 * math.cos(math.radians(ang)))
        py = cy + int(56 * math.sin(math.radians(ang)))
        draw.ellipse([px - 10, py - 10, px + 10, py + 10], fill=(247, 243, 234))


def scene_waltz(draw, x, y, w, h):
    """White House briefing-room podium with columns and flag."""
    draw.rectangle([x, y, x + w, y + h], fill=(30, 58, 95))
    for i in range(3):
        cx = x + int(w * (0.20 + 0.30 * i))
        draw.rectangle([cx - 10, y + 14, cx + 10, y + h - 40], fill=(232, 226, 210))
        draw.rectangle([cx - 16, y + 8, cx + 16, y + 16], fill=(232, 226, 210))
    # flag
    fx, fy = x + int(w * 0.62), y + 12
    draw.line([(fx, fy), (fx, fy + 56)], fill=(200, 200, 200), width=3)
    draw.rectangle([fx, fy, fx + 52, fy + 34], fill=(178, 34, 34))
    for s in range(4):
        draw.rectangle([fx, fy + s * 9, fx + 52, fy + s * 9 + 4], fill=(255, 255, 255))
    draw.rectangle([fx, fy, fx + 22, fy + 16], fill=(30, 58, 95))
    # podium
    px, py = x + int(w * 0.30), y + int(h * 0.62)
    draw.rectangle([px, py, px + int(w * 0.40), y + h - 6], fill=(90, 52, 22))
    draw.rectangle([px - 6, py - 6, px + int(w * 0.40) + 6, py + 4], fill=(122, 72, 32))
    draw.ellipse([px + int(w * 0.20) - 10, py - 26, px + int(w * 0.20) + 10, py - 6],
                 fill=(247, 243, 234))


def scene_football(draw, x, y, w, h):
    """A pitch, a goal and a ball in the net's corner."""
    draw.rectangle([x, y, x + w, y + h], fill=(34, 139, 34))
    for i in range(4):
        draw.rectangle([x, y + i * (h // 4), x + w, y + (i + 1) * (h // 4)],
                       fill=(28, 120, 28) if i % 2 else (34, 139, 34))
    draw.ellipse([x + w // 2 - 26, y + h // 2 - 26, x + w // 2 + 26, y + h // 2 + 26],
                 outline=(255, 255, 255), width=3)
    draw.line([(x + w // 2, y), (x + w // 2, y + h)], fill=(255, 255, 255), width=3)
    # goal
    gx, gy = x + int(w * 0.62), y + 12
    draw.rectangle([gx, gy, gx + 84, gy + 44], outline=(255, 255, 255), width=3)
    for vx in range(gx + 12, gx + 84, 12):
        draw.line([(vx, gy), (vx, gy + 44)], fill=(255, 255, 255), width=1)
    # ball
    bx, by = x + int(w * 0.16), y + int(h * 0.58)
    draw.ellipse([bx - 16, by - 16, bx + 16, by + 16], fill=(255, 255, 255), outline=INK, width=2)
    draw.polygon([(bx, by - 7), (bx + 7, by - 2), (bx + 4, by + 7),
                  (bx - 4, by + 7), (bx - 7, by - 2)], fill=INK)


def scene_fire(draw, x, y, w, h):
    """A tunnel mouth with fire glow inside."""
    draw.rectangle([x, y, x + w, y + h], fill=(52, 52, 54))
    draw.pieslice([x + int(w * 0.18), y + int(h * 0.16), x + int(w * 0.82), y + h - 8],
                  180, 360, fill=(20, 20, 22))
    draw.arc([x + int(w * 0.18), y + int(h * 0.16), x + int(w * 0.82), y + h - 8],
             180, 360, fill=(247, 243, 234), width=3)
    # flames
    fx, fy = x + w // 2, y + int(h * 0.62)
    for k, col in enumerate(((255, 140, 0), (255, 200, 0), (255, 240, 160))):
        draw.polygon([(fx - 34 + k * 8, fy + 18), (fx - 10, fy - 26 + k * 10),
                      (fx + 2, fy - 2), (fx + 14, fy - 30 + k * 12),
                      (fx + 34 - k * 8, fy + 18)], fill=col)
    # road lines
    for i in range(3):
        ry = y + h - 26 - i * 10
        draw.line([(x + w // 2 - 4, ry), (x + w // 2 + 4, ry)], fill=(255, 204, 0), width=3)


# --- stories (verified from live reporting, 5-6 Dec 2026) ------------------
LEAD = {
    "kicker": "LEAD  ·  STILL DEVELOPING",
    "headline": "Jet down in the Gulf: pilot rescued by robot boat as Iran claims a US vessel",
    "body": ("A US F-16 went down near the Strait of Hormuz on Friday; its "
             "pilot was pulled from the sea by an unmanned Saronic Corsair "
             "boat. Iran then claimed it had seized a US vessel in the strait."),
    "source": "Sources: Associated Press, Reuters  ·  Reported 5 December 2026",
}

TODAY = [
    {
        "scene": scene_gambia,
        "headline": "Gambia counts on as results due tonight",
        "body": ("Gambians voted on Saturday, dropping marbles into drums. "
                 "Barrow seeks a third term; results due tonight."),
        "source": "Reuters, AP  ·  6 Dec 2026",
    },
    {
        "scene": scene_modi,
        "headline": "Modi opens police chiefs' meet in Tirupati",
        "body": ("PM Narendra Modi attends the 61st conference of police "
                 "chiefs in Andhra Pradesh."),
        "source": "The Daily Jagran  ·  6 Dec 2026",
    },
    {
        "scene": scene_henna,
        "headline": "Henna joins UNESCO heritage list",
        "body": ("Henna is recognised by UNESCO as Intangible Cultural "
                 "Heritage, taking India's total to 17 inscriptions."),
        "source": "The Daily Jagran  ·  6 Dec 2026",
    },
]

WEEKEND = [
    {
        "scene": scene_waltz,
        "headline": "Trump names Waltz as press secretary",
        "body": ("UN Ambassador Mike Waltz takes the White House podium "
                 "on 1 January, ending a vacancy open since October."),
        "source": "Associated Press  ·  4 Dec 2026",
    },
    {
        "scene": scene_football,
        "headline": "United win at last; Villa roar back from 3-0",
        "body": ("Manchester United beat Coventry for a first league win "
                 "since August; Villa drew 3-3 with Palace from 3-0 down."),
        "source": "Flashscore  ·  5 Dec 2026",
    },
    {
        "scene": scene_fire,
        "headline": "Tunnel fire kills more than 20 in Fujian",
        "body": ("A truck fire in the Jikeng tunnel in Fujian province "
                 "killed at least 22 people, state media reported."),
        "source": "South China Morning Post  ·  5 Dec 2026",
    },
]

FOOTER = ("In brief (5 Dec): Trump invites Nigeria and Kenya to the G20 summit in Miami "
          "on 14-15 Dec  ·  Nvidia delays its quarterly filing  ·  Today: North London "
          "derby, Tottenham v Arsenal, and the Tyne-Wear derby, Newcastle v Sunderland.")


def small_card(draw, x, y, w, h, story):
    card(draw, x, y, w, h)
    art_h = 84
    story["scene"](draw, x + 2, y + 2, w - 4, art_h)
    draw.line([(x, y + art_h + 2), (x + w, y + art_h + 2)], fill=CARD_LINE, width=2)
    tx = x + 12
    ty = y + art_h + 12
    ty = para(draw, (tx, ty), story["headline"], F_HEAD, w - 24, leading=22)
    # body must never reach the source line: cap its lines to the space left
    body_lines = wrap(draw, story["body"], F_BODY, w - 24)
    max_lines = max(1, (y + h - 28 - (ty + 2)) // 16)
    for line in body_lines[:max_lines]:
        draw.text((tx, ty + 2), line, font=F_BODY, fill=SOFT_INK)
        ty += 16
    draw.text((tx, y + h - 22), story["source"], font=F_SRC, fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # side margin

    # masthead
    rule(d, M, 14, W - M, width=3)
    title = "THE SUNDAY PAGE"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 20), title, font=F_TITLE, fill=INK)
    date_line = "SUNDAY 6 DECEMBER 2026"
    dw = d.textlength(date_line, font=F_DATE)
    d.text(((W - dw) / 2, 92), date_line, font=F_DATE, fill=RED)
    sub = "The world as reported by Sunday morning  ·  All dates are the dates each story was reported"
    sw = d.textlength(sub, font=F_SUB)
    d.text(((W - sw) / 2, 114), sub, font=F_SUB, fill=SOFT_INK)
    rule(d, M, 138, W - M, width=2)
    rule(d, M, 142, W - M, width=1)

    # lead story
    ly, lh = 154, 284
    card(d, M, ly, W - 2 * M, lh)
    ax, ay, aw, ah = W - M - 372, ly + 2, 370, lh - 4
    scene_hormuz(d, ax, ay, aw, ah)
    d.line([(ax, ly), (ax, ly + lh)], fill=CARD_LINE, width=2)
    tx = M + 20
    d.text((tx, ly + 16), LEAD["kicker"], font=F_KICKER, fill=RED)
    ty = para(d, (tx, ly + 40), LEAD["headline"], F_LEAD_HEAD, 540, leading=40)
    body_lines = wrap(d, LEAD["body"], F_LEAD_BODY, 540)
    for line in body_lines[:4]:
        d.text((tx, ty + 8), line, font=F_LEAD_BODY, fill=SOFT_INK)
        ty += 21
    d.text((tx, ly + lh - 26), LEAD["source"], font=F_SRC, fill=MUTED)

    # section: today
    y = ly + lh + 12
    d.text((M, y), "TODAY — SUNDAY 6 DECEMBER 2026", font=F_LABEL, fill=INK)
    rule(d, M + 330, y + 8, W - M, width=2)
    y += 26
    cw = (W - 2 * M - 24) // 3
    for i, story in enumerate(TODAY):
        small_card(d, M + i * (cw + 12), y, cw, 224, story)
    y += 224 + 12

    # section: from the weekend
    d.text((M, y), "FROM THE WEEKEND — 4–5 DECEMBER 2026", font=F_LABEL, fill=INK)
    rule(d, M + 372, y + 8, W - M, width=2)
    y += 26
    for i, story in enumerate(WEEKEND):
        small_card(d, M + i * (cw + 12), y, cw, 224, story)
    y += 224 + 8

    # footer
    rule(d, M, y, W - M, width=2)
    para(d, (M, y + 8), FOOTER, F_FOOT, W - 2 * M, fill=SOFT_INK, leading=15)

    img.save(OUT, format="PNG")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
