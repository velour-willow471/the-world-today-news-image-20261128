#!/usr/bin/env python3
"""Draw the 28 November 2026 front page with PIL. Fresh code, written for
this one day's news. Run: python3 draw.py  ->  writes entry.png (1024x1024).
Deterministic: no randomness, no timestamps, fixed fonts and colours."""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "entry.png"

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

NAVY = (22, 35, 63)
GOLD = (217, 164, 65)
CREAM = (246, 241, 229)
PAPER = (255, 253, 246)
INK = (26, 26, 26)
RED = (178, 34, 34)
GREY = (90, 86, 78)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width` pixels."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def band(draw, box, top, bottom, steps=24):
    """Vertical gradient between two colours inside `box`."""
    x0, y0, x1, y1 = box
    for i in range(steps):
        t = i / (steps - 1)
        col = tuple(round(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
        ya = y0 + (y1 - y0) * i // steps
        yb = y0 + (y1 - y0) * (i + 1) // steps
        draw.rectangle([x0, ya, x1, yb], fill=col)


def panel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=PAPER, outline=INK, width=2)
    return (x, y, x + w, y + h)


def story(draw, x, y, w, h, kicker, headline, caption, art, hl_size, cap_size,
          art_frac=0.52, compact=False):
    """One news panel: illustration on top, kicker, headline, caption."""
    panel(draw, x, y, w, h)
    art_h = int(h * art_frac)
    art(draw, x + 2, y + 2, w - 4, art_h)
    draw.line([x, y + art_h + 2, x + w, y + art_h + 2], fill=INK, width=2)
    tx = x + 16
    pad = 8 if compact else 14
    k_adv = 20 if compact else 24
    hl_lead = hl_size + (4 if compact else 6)
    gap = 4 if compact else 6
    cp_lead = cap_size + (4 if compact else 6)
    ty = y + art_h + pad
    draw.text((tx, ty), kicker, font=font(SANS_B, 15), fill=RED)
    ty += k_adv
    hl = font(SERIF_B, hl_size)
    lines = wrap(draw, headline, hl, w - 32)
    ty = text_block(draw, tx, ty, lines, hl, INK, hl_lead)
    ty += gap
    cp = font(SANS, cap_size)
    lines = wrap(draw, caption, cp, w - 32)
    text_block(draw, tx, ty, lines, cp, (58, 54, 48), cp_lead)


# ---- illustrations: simple flat shapes, one per story ----

def art_kunar(draw, x, y, w, h):
    band(draw, (x, y, x + w, y + h), (232, 176, 106), (122, 74, 58))
    # distant hills
    draw.polygon([(x, y + h), (x + w * 0.25, y + h * 0.55),
                  (x + w * 0.5, y + h), (x + w * 0.75, y + h * 0.6),
                  (x + w, y + h)], fill=(94, 58, 48))
    # school building
    bx, by, bw, bh = x + w * 0.18, y + h * 0.52, w * 0.64, h * 0.34
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(238, 226, 200),
                   outline=(60, 40, 28), width=3)
    draw.polygon([(bx - 12, by), (bx + bw / 2, by - h * 0.16),
                  (bx + bw + 12, by)], fill=(122, 52, 40))
    for i in range(4):
        wx = bx + bw * (0.12 + i * 0.22)
        draw.rectangle([wx, by + bh * 0.22, wx + bw * 0.1, by + bh * 0.55],
                       fill=(40, 34, 30))
    draw.rectangle([bx + bw * 0.45, by + bh * 0.55, bx + bw * 0.55, by + bh],
                   fill=(60, 40, 28))
    # smoke plume rising from the roof, kept inside the picture
    cx = bx + bw * 0.72
    for dx, dy, r, col in [
            (0, -4, 20, (120, 110, 100)), (20, -18, 24, (140, 130, 118)),
            (-6, -32, 27, (160, 150, 138)), (16, -44, 29, (178, 168, 156))]:
        draw.ellipse([cx + dx - r, by - h * 0.16 + dy - r,
                      cx + dx + r, by - h * 0.16 + dy + r], fill=col)
    draw.rectangle([x, y + h - h * 0.14, x + w, y + h], fill=(74, 56, 40))


def art_taiwan(draw, x, y, w, h):
    band(draw, (x, y, x + w, y + h), (207, 228, 242), (168, 198, 224))
    # rising sun
    sx, sy, sr = x + w * 0.78, y + h * 0.34, h * 0.2
    for k in range(8):
        ang = k * 3.14159 / 4
        draw.line([sx + (sr + 6) * __import__("math").cos(ang),
                   sy + (sr + 6) * __import__("math").sin(ang),
                   sx + (sr + 22) * __import__("math").cos(ang),
                   sy + (sr + 22) * __import__("math").sin(ang)],
                  fill=(214, 90, 60), width=5)
    draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(214, 90, 60))
    # ballot box
    bx, by, bw, bh = x + w * 0.14, y + h * 0.42, w * 0.42, h * 0.42
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(28, 68, 130),
                   outline=(16, 40, 80), width=3)
    draw.rectangle([bx + bw * 0.2, by - h * 0.1, bx + bw * 0.8, by],
                   fill=(20, 52, 100), outline=(16, 40, 80), width=3)
    draw.line([bx + bw * 0.3, by - h * 0.05, bx + bw * 0.7, by - h * 0.05],
              fill=(246, 241, 229), width=4)
    # ballot paper going in, with a tick
    px = bx + bw * 0.32
    draw.polygon([(px, by - h * 0.52), (px + bw * 0.36, by - h * 0.52),
                  (px + bw * 0.36, by - h * 0.06), (px, by - h * 0.06)],
                 fill=(255, 253, 246), outline=(26, 26, 26))
    draw.line([px + 6, by - h * 0.32, px + bw * 0.16, by - h * 0.2,
               px + bw * 0.3, by - h * 0.46], fill=(34, 120, 60), width=6)


def art_ukraine(draw, x, y, w, h):
    band(draw, (x, y, x + w, y + h), (14, 26, 51), (30, 48, 84))
    # stars
    for sx, sy in [(0.08, 0.15), (0.22, 0.08), (0.4, 0.18), (0.55, 0.07),
                   (0.7, 0.16), (0.86, 0.1), (0.93, 0.26), (0.32, 0.3),
                   (0.62, 0.3), (0.15, 0.34)]:
        draw.ellipse([x + w * sx - 2, y + h * sy - 2,
                      x + w * sx + 2, y + h * sy + 2], fill=(240, 230, 190))
    # searchlight beams
    draw.polygon([(x + w * 0.2, y + h), (x + w * 0.32, y + h * 0.1),
                  (x + w * 0.42, y + h * 0.12), (x + w * 0.34, y + h)],
                 fill=(214, 196, 130))
    draw.polygon([(x + w * 0.8, y + h), (x + w * 0.68, y + h * 0.18),
                  (x + w * 0.6, y + h * 0.2), (x + w * 0.7, y + h)],
                 fill=(214, 196, 130))
    # skyline
    base = y + h
    for bx, bw, bh in [(0.0, 0.18, 0.34), (0.2, 0.14, 0.46), (0.36, 0.2, 0.3),
                       (0.58, 0.16, 0.5), (0.76, 0.12, 0.36), (0.88, 0.12, 0.42)]:
        draw.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base],
                       fill=(8, 12, 24))
        for wy in (0.12, 0.22):
            draw.rectangle([x + w * (bx + 0.04), base - h * (bh - wy),
                            x + w * (bx + 0.08), base - h * (bh - wy - 0.05)],
                           fill=(240, 200, 90))
    # drone swarm
    for dx, dy in [(0.12, 0.22), (0.3, 0.14), (0.48, 0.24), (0.66, 0.12),
                   (0.82, 0.22), (0.55, 0.34), (0.24, 0.36)]:
        px, py = x + w * dx, y + h * dy
        draw.line([px - 8, py, px + 8, py], fill=(230, 230, 230), width=3)
        draw.line([px, py - 8, px, py + 8], fill=(230, 230, 230), width=3)
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(178, 34, 34))


def art_victoria(draw, x, y, w, h):
    band(draw, (x, y, x + w, y + h), (242, 212, 146), (214, 170, 96))
    # sun
    sx, sy, sr = x + w * 0.82, y + h * 0.26, h * 0.16
    draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(240, 190, 80))
    # parliament house
    bx, by, bw, bh = x + w * 0.1, y + h * 0.42, w * 0.8, h * 0.44
    draw.rectangle([bx, by + bh * 0.3, bx + bw, by + bh],
                   fill=(250, 244, 228), outline=(90, 70, 40), width=3)
    draw.polygon([(bx - 8, by + bh * 0.3), (bx + bw / 2, by),
                  (bx + bw + 8, by + bh * 0.3)], fill=(120, 90, 50))
    for i in range(5):
        cx = bx + bw * (0.12 + i * 0.19)
        draw.rectangle([cx, by + bh * 0.38, cx + bw * 0.07, by + bh * 0.92],
                       fill=(200, 178, 130), outline=(90, 70, 40), width=2)
    draw.rectangle([bx + bw * 0.44, by + bh * 0.62, bx + bw * 0.56, by + bh],
                   fill=(90, 70, 40))
    # big green tick on a ballot slip
    px, py = x + w * 0.06, y + h * 0.62
    draw.rectangle([px, py, px + w * 0.2, py + h * 0.26],
                   fill=(255, 253, 246), outline=(26, 26, 26), width=2)
    draw.line([px + 8, py + h * 0.14, px + w * 0.08, py + h * 0.2,
               px + w * 0.17, py + h * 0.05], fill=(34, 120, 60), width=7)
    draw.rectangle([x, y + h - h * 0.14, x + w, y + h], fill=(74, 90, 52))


def art_riyadh(draw, x, y, w, h):
    band(draw, (x, y, x + w, y + h), (16, 28, 51), (38, 56, 92))
    # crescent moon
    mx, my, mr = x + w * 0.85, y + h * 0.2, h * 0.12
    draw.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(240, 230, 190))
    draw.ellipse([mx - mr + 12, my - mr - 4, mx + mr + 12, my + mr - 4],
                 fill=(30, 46, 76))
    # towers
    base = y + h
    for bx, bw, bh in [(0.02, 0.14, 0.4), (0.2, 0.12, 0.55), (0.36, 0.16, 0.34),
                       (0.56, 0.12, 0.48), (0.72, 0.14, 0.62), (0.88, 0.1, 0.44)]:
        draw.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base],
                       fill=(10, 14, 28))
        for wy in (0.1, 0.2, 0.3):
            draw.rectangle([x + w * (bx + 0.03), base - h * (bh - wy),
                            x + w * (bx + 0.07), base - h * (bh - wy - 0.04)],
                           fill=(240, 200, 90))
    # Kingdom Centre arch on the tallest tower
    tx = x + w * 0.72
    draw.polygon([(tx + w * 0.02, base - h * 0.62),
                  (tx + w * 0.12, base - h * 0.62),
                  (tx + w * 0.07, base - h * 0.5)], fill=(38, 56, 92))
    # interceptor trail arcing up to a burst
    pts = []
    for i in range(21):
        t = i / 20
        px = x + w * (0.08 + 0.55 * t)
        py = base - h * (0.08 + 0.75 * t * t + 0.1 * t)
        pts.append((px, py))
    draw.line(pts, fill=(255, 210, 110), width=5)
    bx, by = pts[-1]
    for k in range(8):
        ang = k * 3.14159 / 4
        draw.line([bx, by, bx + 26 * __import__("math").cos(ang),
                   by + 26 * __import__("math").sin(ang)],
                  fill=(255, 220, 130), width=4)
    draw.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(255, 240, 180))


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=4)

    # masthead
    d.rectangle([0, 0, W, 122], fill=NAVY)
    d.text((W / 2, 14), "THE WORLD TODAY", font=font(SERIF_B, 62),
           fill=(255, 253, 246), anchor="ma")
    d.text((W / 2, 84), "SATURDAY 28 NOVEMBER 2026", font=font(SANS_B, 28),
           fill=GOLD, anchor="ma")
    d.line([0, 122, W, 122], fill=GOLD, width=4)
    d.text((W / 2, 134), "THE DAY IN FIVE STORIES  •  KUNAR  •  TAIPEI  •  MOSCOW  •  MELBOURNE  •  RIYADH",
           font=font(SANS_B, 15), fill=GREY, anchor="ma")

    # lead story + right column
    story(d, 24, 158, 640, 396, "AFGHANISTAN",
          "BLAST AT AFGHAN SCHOOL KILLS 10",
          "110 hurt, most of them children, as a mining explosives depot "
          "beside a school in Kunar blows up. Officials blame negligence.",
          art_kunar, 36, 20)
    story(d, 680, 158, 320, 192, "TAIWAN",
          "TAIWAN VOTES — AND SAYS YES TO NUCLEAR",
          "DPP takes Taichung; KMT holds Taipei.",
          art_taiwan, 22, 14, art_frac=0.40, compact=True)
    story(d, 680, 362, 320, 192, "UKRAINE",
          "RUSSIA SAYS IT DOWNED 1,246 DRONES",
          "Kyiv offers a Black Sea ceasefire.",
          art_ukraine, 22, 14, art_frac=0.40, compact=True)

    # bottom row
    story(d, 24, 570, 488, 330, "AUSTRALIA",
          "LANDSLIDE ENDS 12 YEARS OF LABOR",
          "Jess Wilson, 36, to be Victoria's 51st premier — first woman "
          "elected — as Carroll loses his seat.",
          art_victoria, 30, 18)
    story(d, 512, 570, 488, 330, "SAUDI ARABIA",
          "MISSILE AIMED AT RIYADH SHOT DOWN",
          "Saudi defences down a Houthi cruise missile — the third weapon "
          "type fired at the kingdom in 72 hours.",
          art_riyadh, 30, 18)

    # footer ticker
    d.rectangle([0, 916, W, H], fill=NAVY)
    d.text((W / 2, 928), "ALSO: GERMANY PASSES RECORD €556BN BUDGET, 317–260  •  FRANCE: 44,500 MARCH IN PARIS AND BEYOND",
           font=font(SANS_B, 17), fill=(255, 253, 246), anchor="ma")
    d.text((W / 2, 962), "Reported by AP · Reuters · CNN · ABC · CNA  —  Saturday 28 November 2026",
           font=font(SANS, 15), fill=GOLD, anchor="ma")

    img.save(OUT, optimize=True)


if __name__ == "__main__":
    main()
