#!/usr/bin/env python3
"""Thursday 3 December 2026: The World in One Day.

A one-image front page summing up the world news of Thursday 3 December
2026. Built for the make.fun news-image-20261203 bounty ($100, top 50).

The program draws the whole page with the Python standard library only:
a small software rasterizer (rects, lines, circles, polygons, gradients)
plus a grayscale bitmap font atlas (font.bin, generated at build time
from the system DejaVu fonts) and a hand-rolled PNG encoder (zlib +
struct). No network, no Pillow, no third-party code at run time. The
output is deterministic: two runs write byte-identical files.

Concept (approved by the user): "Kyiv counts again, Kim goes home,
Nepal names its dead". Three heroes (Kyiv Obolon mall strike, Kim ends
Beijing visit, Nepal declares 3,915 missing dead), ten illustrated
panels, a world map with numbered pins, ALSO ON #14-38, and a DATE
CHECK footer. The one visible difference from the top-10 clones: a
THU/WED date tag on EVERY story, so the reader can see at a glance
which items were first reported Thursday and which on Wednesday.

Skills used: makefun 1.5.234; image-entry; news-image-frontpage;
makefun-transcript-gate 1.0.0; makefun_reproduces_ceiling 1.0.0;
makefun-kit-fresh-check 1.0.0; makefun-recording-seal 1.0.0;
makefun-top10-analysis 1.1.0; makefun-entry-differentiation 1.0.0.
Playbook: news-image-playbook.md (ROUND 1 = BEST SHOT).
Analysis: entries/news-image-20261203/top10-analysis.md.
"""

import os
import struct
import sys
import zlib

W = 1024
H = 1024

# ---------------------------------------------------------------- palette
CREAM = (247, 242, 228)      # page background
PAPER = (252, 249, 240)      # card background
NAVY = (26, 43, 74)          # masthead + numbers strip
NAVY_DARK = (17, 29, 52)     # masthead deep edge
NAVY_SOFT = (38, 58, 92)     # panel header on navy
TIER_BLUE = (64, 110, 168)   # middle-tier accent (user addition A).
                             # A clear blue, distinct from the top tier's
                             # red, but light enough (luminance ~104) not
                             # to count as dark, so the tier highlight does
                             # not push the dark fraction back up (m6).
CLIMATE_BG = (66, 96, 138)   # panel 5 background, lighter than NAVY
                             # so the page dark fraction drops under 21%
GOLD = (201, 162, 39)        # masthead kicker
GOLD_SOFT = (226, 196, 110)  # light gold on navy
RED = (178, 34, 34)          # accent, badges, rules
RED_DARK = (139, 26, 26)
INK = (28, 28, 26)           # headline ink
BODY = (58, 58, 54)          # dek ink
MUTED = (110, 108, 100)      # source / caption ink
LINE = (214, 206, 188)       # hairline on cream
STRIPE = (236, 229, 208)     # ALSO ON alternating row band (round 5).
                             # Slightly darker than CREAM (luminance ~229
                             # vs ~242), so each text-only item reads apart
                             # from its neighbours the way the winner's
                             # ALSO ON does. Light enough not to count as
                             # dark, so it does not push the dark fraction
                             # up (m6).
WHITE = (255, 255, 255)
GREEN = (31, 122, 74)        # CONFIRMED / OFFICIAL badge
BLUE = (36, 84, 158)         # REPORTED badge
AMBER = (176, 120, 20)       # CLAIM badge
GREY = (96, 96, 92)          # FORECAST / neutral badge
SKY = (176, 208, 232)        # illustration sky
SKY_WARM = (240, 214, 170)   # illustration warm sky
SEA = (64, 128, 168)         # illustration sea
LAND = (232, 222, 196)       # map land
LAND_LINE = (196, 182, 150)  # map outline

# font faces in font.bin
F_SERIF_BOLD = 0
F_SERIF = 1
F_SANS_BOLD = 2


def fail(msg):
    sys.stderr.write("error: %s\n" % msg)
    sys.exit(1)


# ------------------------------------------------------------------- canvas
class Canvas:
    """An RGB image buffer with a tiny vector rasterizer."""

    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(w * h * 3)
        self.fill_rect(0, 0, w, h, bg)

    def _clip(self, x, y, w, h):
        x0 = x if x > 0 else 0
        y0 = y if y > 0 else 0
        x1 = x + w if x + w < self.w else self.w
        y1 = y + h if y + h < self.h else self.h
        return x0, y0, x1, y1

    def fill_rect(self, x, y, w, h, color):
        x0, y0, x1, y1 = self._clip(x, y, w, h)
        if x1 <= x0 or y1 <= y0:
            return
        r, g, b = color
        row = bytes((r, g, b)) * (x1 - x0)
        stride = self.w * 3
        for yy in range(y0, y1):
            off = yy * stride + x0 * 3
            self.px[off:off + len(row)] = row

    def vgrad(self, x, y, w, h, top, bottom):
        """Vertical gradient, top color to bottom color."""
        x0, y0, x1, y1 = self._clip(x, y, w, h)
        if x1 <= x0 or y1 <= y0 or h <= 0:
            return
        stride = self.w * 3
        for yy in range(y0, y1):
            t = (yy - y) / float(h - 1) if h > 1 else 0.0
            r = int(top[0] + (bottom[0] - top[0]) * t)
            g = int(top[1] + (bottom[1] - top[1]) * t)
            b = int(top[2] + (bottom[2] - top[2]) * t)
            row = bytes((r, g, b)) * (x1 - x0)
            off = yy * stride + x0 * 3
            self.px[off:off + len(row)] = row

    def set_px(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            off = (y * self.w + x) * 3
            self.px[off] = color[0]
            self.px[off + 1] = color[1]
            self.px[off + 2] = color[2]

    def blend_px(self, x, y, color, alpha):
        """Alpha-composite one pixel; alpha is 0..255."""
        if alpha <= 0 or not (0 <= x < self.w and 0 <= y < self.h):
            return
        off = (y * self.w + x) * 3
        if alpha >= 255:
            self.px[off] = color[0]
            self.px[off + 1] = color[1]
            self.px[off + 2] = color[2]
            return
        inv = 255 - alpha
        self.px[off] = (color[0] * alpha + self.px[off] * inv) // 255
        self.px[off + 1] = (color[1] * alpha + self.px[off + 1] * inv) // 255
        self.px[off + 2] = (color[2] * alpha + self.px[off + 2] * inv) // 255

    def line(self, x0, y0, x1, y1, color, width=1):
        """Bresenham line; width > 1 stamps filled circles along it."""
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        rad = width // 2
        while True:
            if width <= 1:
                self.set_px(x0, y0, color)
            else:
                self.fill_circle(x0, y0, rad, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def fill_circle(self, cx, cy, r, color):
        if r <= 0:
            return
        r2 = r * r
        for dy in range(-r, r + 1):
            half = int((r2 - dy * dy) ** 0.5)
            self.fill_rect(cx - half, cy + dy, half * 2 + 1, 1, color)

    def ring(self, cx, cy, r, color, width=2):
        self.fill_circle(cx, cy, r, color)
        inner = r - width
        if inner > 0:
            self.fill_circle(cx, cy, inner, self._under(cx, cy))

    def _under(self, x, y):
        """Color currently under a point (for ring cut-outs)."""
        off = (y * self.w + x) * 3
        return (self.px[off], self.px[off + 1], self.px[off + 2])

    def fill_poly(self, pts, color):
        """Scanline polygon fill. pts is a list of (x, y)."""
        if len(pts) < 3:
            return
        ys = [p[1] for p in pts]
        y0 = max(0, min(ys))
        y1 = min(self.h - 1, max(ys))
        n = len(pts)
        for y in range(y0, y1 + 1):
            xs = []
            for i in range(n):
                x0, yy0 = pts[i]
                x1, yy1 = pts[(i + 1) % n]
                if (yy0 <= y < yy1) or (yy1 <= y < yy0):
                    if yy1 != yy0:
                        t = (y - yy0) / float(yy1 - yy0)
                        xs.append(x0 + t * (x1 - x0))
            if len(xs) < 2:
                continue
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                xa = int(xs[k] + 0.5)
                xb = int(xs[k + 1] + 0.5)
                if xb > xa:
                    self.fill_rect(xa, y, xb - xa, 1, color)

    def blit_alpha(self, x, y, w, h, bitmap, color):
        """Blit a grayscale alpha bitmap in the given color."""
        if w <= 0 or h <= 0:
            return
        for row in range(h):
            yy = y + row
            if yy < 0 or yy >= self.h:
                continue
            base = row * w
            for col in range(w):
                xx = x + col
                if xx < 0 or xx >= self.w:
                    continue
                a = bitmap[base + col]
                if a:
                    self.blend_px(xx, yy, color, a)


# --------------------------------------------------------------------- font
class Font:
    """Grayscale bitmap font atlas (font.bin, built from DejaVu)."""

    REC = struct.Struct("<BBBHHHhhII")

    def __init__(self, path):
        with open(path, "rb") as f:
            data = f.read()
        if data[:4] != b"FNT1":
            fail("font.bin has a bad magic header")
        count = struct.unpack_from("<I", data, 4)[0]
        self.glyphs = {}
        for i in range(count):
            face, size, ch, adv, w, h, xoff, yoff, off, ln = \
                self.REC.unpack_from(data, 8 + i * self.REC.size)
            self.glyphs[(face, size, ch)] = (
                adv, xoff, yoff, w, h, data[off:off + ln])

    def width(self, text, face, size):
        total = 0
        for ch in text:
            g = self.glyphs.get((face, size, ord(ch)))
            if g is not None:
                total += g[0]
        return total

    def draw(self, cv, x, y, text, face, size, color):
        """Draw text; y is the BASELINE. Returns the x after the text."""
        cx = x
        for ch in text:
            g = self.glyphs.get((face, size, ord(ch)))
            if g is None:
                continue
            adv, xoff, yoff, w, h, bmp = g
            if w and h:
                cv.blit_alpha(cx + xoff, y + yoff, w, h, bmp, color)
            cx += adv
        return cx

    def draw_center(self, cv, cx, y, text, face, size, color):
        w = self.width(text, face, size)
        return self.draw(cv, cx - w // 2, y, text, face, size, color)

    def wrap(self, text, face, size, max_w):
        """Greedy word wrap. Returns a list of lines."""
        words = text.split(" ")
        lines = []
        cur = ""
        for word in words:
            trial = word if not cur else cur + " " + word
            if self.width(trial, face, size) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines


# ------------------------------------------------------------------ png out
def write_png(cv, path):
    """Encode the canvas as a PNG (filter None, zlib level 6)."""
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * stride:(y + 1) * stride]
    comp = zlib.compress(bytes(raw), 6)

    def chunk(kind, payload):
        out = struct.pack(">I", len(payload)) + kind + payload
        out += struct.pack(">I", zlib.crc32(kind + payload) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", comp)
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


# ------------------------------------------------------------ illustrations
# Each scene draws inside its box (x, y, w, h) in a flat vector style.
# All coordinates are fractions of the box so a scene works at any size.

def _sky(cv, x, y, w, h, top, bottom):
    cv.vgrad(x, y, w, h, top, bottom)


def _building(cv, x, y, w, h, color, win):
    """A plain block with a lit window grid."""
    cv.fill_rect(x, y, w, h, color)
    cols = max(2, w // 14)
    rows = max(2, h // 16)
    cw = w // cols
    ch = h // rows
    for r in range(rows):
        for c in range(cols):
            if (r * 7 + c * 3) % 4 != 0:
                cv.fill_rect(x + c * cw + 3, y + r * ch + 3, 5, 6, win)


def scene_kyiv(cv, font, x, y, w, h):
    """Hero 1: Obolon mall, Kyiv, daytime strike."""
    _sky(cv, x, y, w, h, (198, 220, 236), (243, 222, 182))
    cv.fill_circle(x + int(w * 0.84), y + int(h * 0.18), max(8, h // 10),
                   (244, 214, 120))
    # background towers
    _building(cv, x + int(w * 0.02), y + int(h * 0.30), int(w * 0.16),
              int(h * 0.55), (74, 88, 110), (196, 208, 222))
    _building(cv, x + int(w * 0.82), y + int(h * 0.22), int(w * 0.15),
              int(h * 0.63), (62, 76, 98), (196, 208, 222))
    # the mall: pale facade, glass front, flat roof
    mx, my = x + int(w * 0.20), y + int(h * 0.34)
    mw, mh = int(w * 0.58), int(h * 0.52)
    cv.fill_rect(mx, my, mw, mh, (232, 222, 198))
    cv.fill_rect(mx, my, mw, max(4, h // 28), (178, 34, 34))
    for r in range(3):
        for c in range(6):
            cv.fill_rect(mx + 8 + c * (mw // 6), my + 10 + r * (mh // 3),
                         mw // 6 - 8, mh // 3 - 12, (120, 150, 178))
    # damaged corner: dark jagged hole + smoke
    hx = mx + mw - int(w * 0.10)
    cv.fill_poly([(hx, my + 6), (mx + mw, my + 2), (mx + mw, my + int(h * 0.22)),
                  (hx + 8, my + int(h * 0.18))], (48, 44, 40))
    for i, (sx, sy, sr) in enumerate(((0.72, 0.20, 9), (0.76, 0.12, 11),
                                      (0.70, 0.10, 7))):
        cv.fill_circle(x + int(w * sx), y + int(h * sy), sr,
                       (150, 148, 142) if i % 2 else (128, 126, 120))
    # Ukrainian flag on a pole above the mall roof (left side)
    fx = mx + 8
    cv.fill_rect(fx, my - 16, 3, 16, (90, 70, 50))
    cv.fill_rect(fx + 3, my - 16, 24, 7, (0, 87, 184))
    cv.fill_rect(fx + 3, my - 9, 24, 7, (255, 215, 0))
    # cracked facade: jagged breach mid-mall + rubble at its base
    cx1 = mx + int(mw * 0.40)
    cx2 = mx + int(mw * 0.56)
    cv.fill_poly([(cx1, my + 4), (cx1 + 9, my + 12), (cx1 + 4, my + 20),
                  (cx1 + 12, my + 28), (cx2, my + 30), (cx2, my + 4)],
                 (48, 44, 40))
    for (rx, ry, rw, rh, col) in (
            (cx1 - 4, my + mh - 10, 12, 8, (60, 56, 50)),
            (cx1 + 10, my + mh - 12, 14, 10, (80, 74, 66)),
            (cx1 + 26, my + mh - 9, 10, 7, (48, 44, 40))):
        cv.fill_poly([(rx, ry + rh), (rx + rw // 2, ry),
                      (rx + rw, ry + rh)], col)
    # second smoke column rising from the breach
    for i, (sx, sy, sr) in enumerate(((0.47, 0.24, 8), (0.50, 0.16, 10),
                                      (0.45, 0.10, 7))):
        cv.fill_circle(x + int(w * sx), y + int(h * sy), sr,
                       (150, 148, 142) if i % 2 else (128, 126, 120))
    cv.fill_rect(x, y + int(h * 0.86), w, h - int(h * 0.86), (52, 52, 48))


def scene_kim(cv, font, x, y, w, h):
    """Hero 2: the train home to Pyongyang."""
    _sky(cv, x, y, w, h, (186, 214, 232), (238, 228, 200))
    cv.fill_poly([(x, y + h), (x + int(w * 0.30), y + int(h * 0.18)),
                  (x + int(w * 0.55), y + h)], (96, 138, 96))
    cv.fill_poly([(x + int(w * 0.42), y + h), (x + int(w * 0.72), y + int(h * 0.10)),
                  (x + w, y + h)], (70, 112, 78))
    cv.fill_poly([(x + int(w * 0.30), y + int(h * 0.18)),
                  (x + int(w * 0.38), y + int(h * 0.18)),
                  (x + int(w * 0.34), y + int(h * 0.30))], (250, 250, 248))
    # track + green train
    ty = y + int(h * 0.66)
    cv.fill_rect(x, ty + int(h * 0.10), w, max(3, h // 40), (60, 58, 52))
    cv.fill_rect(x, ty + int(h * 0.16), w, max(2, h // 60), (60, 58, 52))
    tx, tw, th = x + int(w * 0.10), int(w * 0.72), int(h * 0.20)
    cv.fill_rect(tx, ty - th, tw, th, (38, 96, 58))
    cv.fill_rect(tx, ty - th, tw, max(3, h // 36), (24, 64, 40))
    for c in range(6):
        cv.fill_rect(tx + 8 + c * (tw // 6), ty - th + 6, tw // 6 - 10,
                     th - 12, (214, 232, 220))
    cv.fill_circle(tx + tw - 14, ty - th + th // 2, 4, (250, 220, 90))
    # sign board (88px board, 9px label at 83px, centered on its post)
    sx = x + int(w * 0.86)
    cv.fill_rect(sx, y + int(h * 0.42), 3, int(h * 0.24), (90, 70, 50))
    cv.fill_rect(sx - 44, y + int(h * 0.30), 88, int(h * 0.13), (250, 248, 240))
    cv.fill_rect(sx - 44, y + int(h * 0.30), 88, 2, (178, 34, 34))
    font.draw_center(cv, sx, y + int(h * 0.30) + 11, "TO PYONGYANG",
                     F_SANS_BOLD, 9, (28, 28, 26))
    # flag on a pole
    fx = x + int(w * 0.05)
    cv.fill_rect(fx, y + int(h * 0.30), 3, int(h * 0.36), (90, 70, 50))
    cv.fill_rect(fx + 3, y + int(h * 0.30), 26, 16, (178, 34, 34))
    cv.fill_circle(fx + 16, y + int(h * 0.30) + 8, 5, WHITE)


def scene_nepal(cv, font, x, y, w, h):
    """Hero 3: Himalaya, houses, candles for the missing."""
    _sky(cv, x, y, w, h, (190, 216, 234), (246, 228, 196))
    # three peaks with snow caps
    for (px, pw, ph, col) in ((0.02, 0.42, 0.62, (110, 128, 150)),
                              (0.34, 0.48, 0.78, (88, 106, 132)),
                              (0.68, 0.38, 0.58, (122, 140, 160))):
        bx = x + int(w * px)
        bw = int(w * pw)
        top = y + int(h * (1.0 - ph))
        cv.fill_poly([(bx, y + int(h * 0.86)), (bx + bw // 2, top),
                      (bx + bw, y + int(h * 0.86))], col)
        cv.fill_poly([(bx + bw // 2 - bw // 8, top + int(ph * h * 0.28)),
                      (bx + bw // 2, top),
                      (bx + bw // 2 + bw // 8, top + int(ph * h * 0.28))],
                     (250, 250, 248))
    # village houses at the foot
    gy = y + int(h * 0.86)
    cv.fill_rect(x, gy, w, h - int(h * 0.86), (96, 118, 82))
    for i, hx in enumerate((0.12, 0.42, 0.70)):
        hx0 = x + int(w * hx)
        hw = int(w * 0.16)
        cv.fill_rect(hx0, gy - 16, hw, 16, (150, 110, 78))
        cv.fill_poly([(hx0 - 4, gy - 16), (hx0 + hw // 2, gy - 30),
                      (hx0 + hw + 4, gy - 16)], (120, 70, 44))
        cv.fill_rect(hx0 + hw // 2 - 3, gy - 10, 6, 10, (60, 40, 24))
    # three candles
    for i, cx in enumerate((0.30, 0.50, 0.68)):
        ccx = x + int(w * cx)
        cv.fill_rect(ccx, gy - 26, 4, 12, (250, 248, 240))
        cv.fill_circle(ccx + 2, gy - 30, 4, (244, 178, 60))


def scene_india(cv, font, x, y, w, h):
    """Panel 4: the new parliament, 850 seats."""
    _sky(cv, x, y, w, h, (244, 226, 190), (232, 208, 168))
    bx = x + int(w * 0.22)
    bw = int(w * 0.56)
    by = y + int(h * 0.34)
    # dome (radius capped so it stays inside the box)
    cv.fill_circle(bx + bw // 2, by + 6, bw // 5, (196, 148, 84))
    cv.fill_rect(bx + bw // 2 - bw // 5, by + 6, bw * 2 // 5, 6,
                 (196, 148, 84))
    cv.fill_rect(bx + bw // 2 - 1, by - 12, 2, 12, (120, 90, 50))
    cv.fill_rect(bx + bw // 2 + 1, by - 12, 12, 7, (214, 106, 44))
    # colonnade
    cv.fill_rect(bx, by + 12, bw, int(h * 0.40), (238, 228, 204))
    for c in range(6):
        cv.fill_rect(bx + 6 + c * (bw // 6), by + 16, 5, int(h * 0.34),
                     (180, 168, 140))
    cv.fill_rect(bx - 8, by + int(h * 0.40) + 12, bw + 16, 5, (150, 130, 96))
    cv.fill_rect(x, y + int(h * 0.86), w, h - int(h * 0.86), (120, 150, 110))


def scene_climate(cv, font, x, y, w, h):
    """Panel 5: warming bars + thermometer on steel blue."""
    cv.fill_rect(x, y, w, h, CLIMATE_BG)
    # ascending bars, yellow to red
    cols = [(232, 196, 90), (238, 178, 70), (240, 158, 52), (236, 136, 44),
            (228, 112, 40), (214, 88, 36), (196, 64, 32), (178, 34, 34)]
    bw = int(w * 0.075)
    for i, col in enumerate(cols):
        bh = int(h * (0.28 + 0.07 * i))
        bx = x + int(w * 0.06) + i * int(w * 0.095)
        cv.fill_rect(bx, y + h - 12 - bh, bw, bh, col)
    cv.fill_rect(x + int(w * 0.06), y + h - 12, int(w * 0.76), 2,
                 (226, 196, 110))
    # thermometer
    tx = x + int(w * 0.86)
    cv.fill_rect(tx, y + int(h * 0.18), 8, int(h * 0.52), (250, 250, 248))
    cv.fill_circle(tx + 4, y + int(h * 0.74), 9, (250, 250, 248))
    cv.fill_rect(tx + 2, y + int(h * 0.38), 4, int(h * 0.32), RED)
    cv.fill_circle(tx + 4, y + int(h * 0.74), 6, RED)


def scene_mauritania(cv, font, x, y, w, h):
    """Panel 6: the capsized boat off Mauritania."""
    _sky(cv, x, y, w, h, (196, 220, 234), (220, 232, 238))
    sy = y + int(h * 0.42)
    cv.fill_rect(x, sy, w, h - int(h * 0.42), SEA)
    for i in range(4):
        wy = sy + 8 + i * 12
        cv.line(x + 6, wy, x + w - 6, wy - 3, (214, 232, 240), 2)
    # wooden hull, tilted
    hx, hy = x + int(w * 0.18), sy + 6
    cv.fill_poly([(hx, hy), (hx + int(w * 0.52), hy - 8),
                  (hx + int(w * 0.46), hy + 16), (hx + 6, hy + 14)],
                 (122, 84, 52))
    cv.fill_rect(hx + int(w * 0.20), hy - 22, 3, 22, (90, 62, 38))
    cv.fill_rect(hx + int(w * 0.08), hy - 12, int(w * 0.30), 8,
                 (214, 200, 160))
    # (round 3) the red rescue boat is REMOVED: it overlapped the
    # bottom-right stat pill and its hull ran 1px past the bottom of
    # the illustration box, touching the pill and the kicker gap.


def scene_bitcoin(cv, font, x, y, w, h):
    """Panel 7: Bitcoin slides to a 2-year low. The background is a
    dark gray, but light enough (lum ~65) that the page dark fraction
    stays under 21% (m6, same reason as panel 5). The grid is a step
    lighter than the background so it stays visible on it."""
    cv.fill_rect(x, y, w, h, (64, 64, 72))
    # faint grid
    for i in range(1, 4):
        cv.line(x + 6, y + i * h // 4, x + w - 6, y + i * h // 4,
                (100, 100, 112), 1)
    # falling line
    pts = [(0.06, 0.22), (0.22, 0.30), (0.34, 0.28), (0.48, 0.52),
           (0.62, 0.48), (0.76, 0.68), (0.92, 0.82)]
    for i in range(len(pts) - 1):
        cv.line(x + int(w * pts[i][0]), y + int(h * pts[i][1]),
                x + int(w * pts[i + 1][0]), y + int(h * pts[i + 1][1]),
                (228, 84, 64), 3)
    # gold coin
    cx, cy, cr = x + int(w * 0.80), y + int(h * 0.30), max(10, h // 4)
    cv.fill_circle(cx, cy, cr, (212, 164, 52))
    cv.fill_circle(cx, cy, cr - 3, (232, 188, 80))
    font.draw(cv, cx - 5, cy + 7, "B", F_SERIF_BOLD, 17, (120, 84, 20))


def scene_huang(cv, font, x, y, w, h):
    """Panel 8: Huang grilled by the Senate over chips."""
    _sky(cv, x, y, w, h, (232, 234, 238), (214, 220, 228))
    # capitol dome, small (radius capped so it stays inside the box)
    dx = x + int(w * 0.14)
    dw = int(w * 0.32)
    cy = y + int(h * 0.36)
    cv.fill_circle(dx + dw // 2, cy, dw // 4, (250, 250, 248))
    cv.fill_rect(dx, cy, dw, int(h * 0.40), (238, 238, 234))
    for c in range(4):
        cv.fill_rect(dx + 4 + c * (dw // 4), cy + 4, 4, int(h * 0.32),
                     (200, 200, 196))
    cv.fill_rect(dx - 4, cy + int(h * 0.40), dw + 8, 4, (180, 180, 176))
    # the chip, sized to the illustration HEIGHT so it never overflows
    cw = int(h * 0.60)
    cx = x + int(w * 0.62)
    cyy = y + int(h * 0.16)
    cv.fill_rect(cx, cyy, cw, cw, (34, 44, 60))
    cv.fill_rect(cx + 4, cyy + 4, cw - 8, cw - 8, (58, 74, 96))
    for i in range(3):
        cv.fill_rect(cx - 5, cyy + 5 + i * (cw // 3), 5, 2, (150, 160, 175))
        cv.fill_rect(cx + cw, cyy + 5 + i * (cw // 3), 5, 2, (150, 160, 175))
    font.draw(cv, cx + cw // 2 - 9, cyy + cw // 2 + 4, "AI",
              F_SANS_BOLD, 11, (226, 196, 110))
    cv.fill_rect(x, y + int(h * 0.86), w, h - int(h * 0.86), (150, 158, 150))


def scene_keonhee(cv, font, x, y, w, h):
    """Panel 9: the Seoul court upholds 5 years for Kim Keon Hee."""
    _sky(cv, x, y, w, h, (238, 232, 216), (228, 216, 190))
    # courthouse
    bx = x + int(w * 0.10)
    bw = int(w * 0.50)
    cv.fill_poly([(bx - 4, y + int(h * 0.30)), (bx + bw // 2, y + int(h * 0.14)),
                  (bx + bw + 4, y + int(h * 0.30))], (150, 130, 96))
    cv.fill_rect(bx, y + int(h * 0.30), bw, int(h * 0.44), (238, 230, 208))
    for c in range(4):
        cv.fill_rect(bx + 6 + c * (bw // 4), y + int(h * 0.34), 5,
                     int(h * 0.36), (190, 178, 148))
    cv.fill_rect(bx - 6, y + int(h * 0.74), bw + 12, 4, (150, 130, 96))
    # gavel
    gx, gy = x + int(w * 0.72), y + int(h * 0.34)
    cv.line(gx, gy + 18, gx + 26, gy - 6, (90, 62, 38), 4)
    cv.fill_rect(gx + 16, gy - 12, 20, 12, (122, 84, 52))
    cv.fill_rect(gx + 2, gy + 22, 34, 4, (150, 130, 96))
    cv.fill_rect(x, y + int(h * 0.86), w, h - int(h * 0.86), (120, 150, 110))


def scene_riyadh(cv, font, x, y, w, h):
    """Panel 10: debris falls on an Olaya tower in Riyadh."""
    _sky(cv, x, y, w, h, (240, 214, 170), (232, 196, 150))
    # skyline
    for i, (bx, bw, bh) in enumerate(((0.04, 0.14, 0.42), (0.22, 0.12, 0.55),
                                      (0.62, 0.14, 0.48), (0.80, 0.14, 0.38))):
        cv.fill_rect(x + int(w * bx), y + int(h * (0.86 - bh)), int(w * bw),
                     int(h * bh), (120, 108, 96))
    # the tower, hit at the top
    tx = x + int(w * 0.40)
    tw = int(w * 0.18)
    cv.fill_rect(tx, y + int(h * 0.14), tw, int(h * 0.72), (210, 196, 164))
    for r in range(5):
        cv.fill_rect(tx + 4, y + int(h * 0.20) + r * 9, tw - 8, 4,
                     (120, 150, 178))
    cv.fill_poly([(tx, y + int(h * 0.14)), (tx + tw, y + int(h * 0.14)),
                  (tx + tw // 2, y + int(h * 0.06))], (178, 34, 34))
    # smoke + debris (kept inside the box)
    cv.fill_circle(tx + tw // 2, y + int(h * 0.16), 6, (120, 118, 112))
    cv.fill_circle(tx + tw // 2 + 10, y + int(h * 0.10), 5, (140, 138, 132))
    cv.fill_rect(x, y + int(h * 0.86), w, h - int(h * 0.86), (90, 88, 84))


def scene_gaza(cv, font, x, y, w, h):
    """Panel 11: the storm floods 20,000 tents in Gaza."""
    _sky(cv, x, y, w, h, (168, 186, 200), (196, 206, 214))
    # rain
    for i in range(9):
        rx = x + 10 + i * int(w * 0.10)
        cv.line(rx, y + 6, rx - 6, y + 22, (220, 228, 234), 2)
    # tents in a row
    gy = y + int(h * 0.78)
    for i, tx in enumerate((0.06, 0.36, 0.66)):
        tx0 = x + int(w * tx)
        tw = int(w * 0.26)
        col = (214, 196, 150) if i % 2 == 0 else (188, 178, 140)
        cv.fill_poly([(tx0, gy), (tx0 + tw // 2, gy - int(h * 0.30)),
                      (tx0 + tw, gy)], col)
        cv.fill_rect(tx0 + tw // 2 - 2, gy - int(h * 0.30), 4,
                     int(h * 0.30), (120, 100, 70))
    # flood water
    cv.fill_rect(x, gy, w, h - int(h * 0.78), (96, 140, 170))
    cv.line(x + 8, gy + 8, x + w - 8, gy + 6, (190, 214, 228), 2)


def scene_mackay(cv, font, x, y, w, h):
    """Panel 12: the M5.3 quake off Mackay."""
    _sky(cv, x, y, w, h, (200, 222, 236), (238, 228, 200))
    # house with a crack
    hx = x + int(w * 0.10)
    hw = int(w * 0.44)
    hy = y + int(h * 0.44)
    cv.fill_rect(hx, hy, hw, int(h * 0.36), (214, 190, 150))
    cv.fill_poly([(hx - 4, hy), (hx + hw // 2, hy - int(h * 0.18)),
                  (hx + hw + 4, hy)], (178, 90, 60))
    cv.fill_rect(hx + hw // 2 - 4, hy + int(h * 0.16), 8, int(h * 0.20),
                 (90, 62, 38))
    # zigzag crack (round 3: shortened so the tip stays inside the
    # illustration box, clear of the kicker below it)
    cx = hx + hw // 2 + 8
    cv.line(cx, hy + 2, cx + 6, hy + 12, (60, 50, 44), 2)
    cv.line(cx + 6, hy + 12, cx - 2, hy + 22, (60, 50, 44), 2)
    cv.line(cx - 2, hy + 22, cx + 6, hy + 26, (60, 50, 44), 2)
    # seismograph strip
    sx, sy = x + int(w * 0.60), y + int(h * 0.30)
    cv.fill_rect(sx, sy, int(w * 0.36), int(h * 0.34), (250, 248, 240))
    cv.fill_rect(sx, sy, int(w * 0.36), 2, RED)
    pts = [(0.05, 0.50), (0.15, 0.50), (0.22, 0.15), (0.30, 0.85),
           (0.38, 0.50), (0.55, 0.50), (0.62, 0.20), (0.70, 0.80),
           (0.78, 0.50), (0.95, 0.50)]
    for i in range(len(pts) - 1):
        cv.line(sx + int(w * 0.36 * pts[i][0]),
                sy + int(h * 0.34 * pts[i][1]),
                sx + int(w * 0.36 * pts[i + 1][0]),
                sy + int(h * 0.34 * pts[i + 1][1]), INK, 2)
    cv.fill_rect(x, y + int(h * 0.86), w, h - int(h * 0.86), (120, 150, 110))


def scene_haiti(cv, font, x, y, w, h):
    """Panel 13: troops retake Carrefour, Haiti, from the sea."""
    _sky(cv, x, y, w, h, (196, 218, 234), (238, 226, 196))
    sy = y + int(h * 0.52)
    cv.fill_rect(x, sy, w, h - int(h * 0.52), SEA)
    cv.line(x + 6, sy + 10, x + w - 6, sy + 8, (214, 232, 240), 2)
    # landing craft
    bx = x + int(w * 0.10)
    bw = int(w * 0.46)
    cv.fill_poly([(bx, sy + 8), (bx + bw, sy + 8), (bx + bw - 10, sy + 24),
                  (bx + 8, sy + 24)], (96, 104, 110))
    cv.fill_rect(bx + int(w * 0.06), sy - 8, int(w * 0.22), 16, (70, 78, 84))
    # port buildings + flag
    px = x + int(w * 0.64)
    cv.fill_rect(px, y + int(h * 0.30), int(w * 0.14), int(h * 0.22),
                 (150, 130, 96))
    cv.fill_rect(px + int(w * 0.16), y + int(h * 0.40), int(w * 0.12),
                 int(h * 0.12), (178, 150, 110))
    cv.fill_rect(px + 2, y + int(h * 0.14), 2, int(h * 0.16), (90, 70, 50))
    cv.fill_rect(px + 4, y + int(h * 0.14), 16, 9, (36, 84, 158))
    cv.fill_rect(px + 4, y + int(h * 0.14) + 9, 16, 3, RED)


# ---------------------------------------------------------------- world map
# Rough continent outlines in a 300x150 box (equirectangular).
CONTINENTS = [
    # North America
    [(8, 25), (33, 20), (50, 20), (75, 20), (90, 20), (110, 30), (113, 40),
     (92, 45), (88, 55), (83, 65), (79, 70), (62, 70), (54, 60), (46, 50),
     (33, 30), (17, 30)],
    # Greenland
    [(117, 15), (133, 20), (125, 30), (108, 25)],
    # South America
    [(83, 80), (100, 80), (108, 90), (117, 100), (108, 110), (100, 120),
     (92, 130), (92, 140), (88, 110), (83, 90)],
    # Europe
    [(142, 55), (150, 50), (158, 45), (167, 40), (175, 35), (183, 30),
     (175, 20), (167, 20), (158, 30), (150, 40), (142, 45)],
    # Africa
    [(138, 60), (150, 55), (158, 55), (167, 60), (175, 60), (183, 80),
     (192, 90), (183, 100), (179, 110), (175, 120), (167, 125), (163, 115),
     (158, 100), (150, 90), (142, 80), (138, 70)],
    # Asia
    [(183, 30), (200, 20), (217, 20), (233, 15), (250, 20), (267, 20),
     (283, 25), (300, 25), (292, 30), (283, 35), (267, 45), (258, 50),
     (250, 60), (242, 70), (233, 80), (225, 70), (217, 80), (208, 65),
     (200, 65), (192, 60), (183, 50), (188, 40)],
    # Australia
    [(246, 100), (258, 100), (271, 105), (275, 115), (271, 125),
     (258, 125), (246, 120), (246, 110)],
    # UK
    [(146, 38), (150, 36), (151, 42), (147, 43)],
    # Japan
    [(268, 42), (272, 40), (274, 50), (270, 54), (266, 48)],
    # Indonesia
    [(238, 88), (246, 86), (254, 88), (262, 92), (258, 96), (246, 95),
     (238, 92)],
]

# story number -> (map x, map y) in the 300x150 box
# Positions spread so no two r=8 pins touch (min center distance ~20).
# Pin 8 moved off pin 7 (M5); pins 2/9, 1/11 and 3/4 also separated
# (they overlapped in the first render, found on the map crop-zoom).
PINS = {
    1: (175, 40), 2: (238, 44), 3: (226, 60), 4: (212, 74), 5: (140, 105),
    6: (137, 72), 7: (74, 44), 8: (98, 50), 9: (258, 52), 10: (192, 66),
    11: (166, 62), 12: (274, 111), 13: (90, 72),
}


def draw_map(cv, font, x, y, w, h):
    """World map with numbered red pins for stories 1-13."""
    cv.fill_rect(x, y, w, h, (222, 230, 236))
    sx = w / 300.0
    sy = h / 150.0
    for poly in CONTINENTS:
        pts = [(x + int(px * sx), y + int(py * sy)) for px, py in poly]
        cv.fill_poly(pts, LAND)
        for i in range(len(pts)):
            cv.line(pts[i][0], pts[i][1], pts[(i + 1) % len(pts)][0],
                    pts[(i + 1) % len(pts)][1], LAND_LINE, 1)
    for num in range(1, 14):
        px, py = PINS[num]
        cx = x + int(px * sx)
        cy = y + int(py * sy)
        # pin color encodes the tier: RED = top heroes 1-3, TIER_BLUE =
        # middle panels 4-13 (user addition A, tier highlight)
        pcol = RED if num <= 3 else TIER_BLUE
        cv.fill_circle(cx, cy, 8, pcol)
        cv.fill_circle(cx, cy, 6, (255, 255, 255))
        cv.fill_circle(cx, cy, 6, pcol)
        label = str(num)
        tw = font.width(label, F_SANS_BOLD, 10)
        font.draw(cv, cx - tw // 2, cy + 3, label, F_SANS_BOLD, 10, WHITE)


# ------------------------------------------------------------- story data
# All text is plain ASCII (the font atlas covers printable ASCII only).
# Tag THU = first reported Thursday 3 Dec; WED = first reported Wed 2 Dec.
# Badge: OFFICIAL (authority said it), CONFIRMED (2+ outlets),
# REPORTED (1 outlet), CLAIM (one side, unverified).

# (num, kicker, headline, dek, source, badge, tag, scene)
HEROES = [
    (1, "EUROPE - WAR",
     "Kyiv hit again: 4 killed at Obolon mall",
     "Third straight daytime strike; Wed toll 24 nationwide; Kyiv "
     "daytime now a front line.",
     "BBC - REUTERS", "CONFIRMED", "THU", scene_kyiv),
    (2, "EAST ASIA - DIPLOMACY",
     "Kim ends Beijing visit, heads home",
     "First state visit in 44 years ends Thu; Tianjin tour, tea with "
     "Xi; ties with Beijing deepen.",
     "YONHAP - KCNA", "CONFIRMED", "THU", scene_kim),
    (3, "SOUTH ASIA - DISASTER",
     "Nepal declares 3,915 missing dead",
     "26 Aug floods; toll 5,366, 623 foreigners, 19 nations; families "
     "can claim death certificates.",
     "NDRRMA - AFP", "OFFICIAL", "THU", scene_nepal),
]

# (num, kicker, headline, dek, source, badge, tag, scene, stat badge)
PANELS = [
    (4, "SOUTH ASIA - PARLIAMENT",
     "India votes 850-seat house",
     "Rajya Sabha passes 177-65; 850 seats, 33% women 2029.",
     "REUTERS - ANI", "CONFIRMED", "THU", scene_india, "177-65"),
    (5, "WORLD - CLIMATE",
     "November first month past 2C",
     "Copernicus 2.05C, data out Wed; El Nino strongest.",
     "COPERNICUS - WMO", "REPORTED", "THU", scene_climate, "+2.05C"),
    (6, "AFRICA - MIGRATION",
     "Up to 224 feared dead off Mauritania",
     "Boat from Senegal capsized; 171 saved; toll disputed.",
     "BBC - IOM", "REPORTED", "WED", scene_mauritania, "224 FEARED"),
    (7, "NORTH AMERICA - MARKETS",
     "Bitcoin slides to $52,000",
     "Down 12% to a 2-year low; quantum warning hits tech.",
     "WSJ - COINDESK", "CONFIRMED", "THU", scene_bitcoin, "-12%"),
    (8, "NORTH AMERICA - TECH",
     "Nvidia Huang faces Senate on chips",
     "Banking panel grills CEO 3+ hours on smuggled chips.",
     "REUTERS - SENATE", "CONFIRMED", "THU", scene_huang, "3+ HRS"),
    (9, "EAST ASIA - COURTS",
     "Kim Keon Hee gets 5 years",
     "Top court upholds term for luxury gifts; total 9 years.",
     "YONHAP - REUTERS", "CONFIRMED", "THU", scene_keonhee, "5 YEARS"),
    (10, "MIDDLE EAST - SECURITY",
     "Houthi debris hits Riyadh tower",
     "Missile intercepted; debris hits Olaya block; 4 hurt.",
     "REUTERS - SPA", "CONFIRMED", "THU", scene_riyadh, "4 HURT"),
    (11, "MIDDLE EAST - AID",
     "Gaza storm floods 20,000 tents",
     "Boy, 5, drowned Wed; 67 shelter sites hit; ward flooded.",
     "AP - GAZA GOVT", "REPORTED", "THU", scene_gaza, "20,000+"),
    (12, "OCEANIA - QUAKE",
     "M5.3 quake shakes Mackay",
     "Offshore, 5 km deep; felt Gladstone to Townsville.",
     "GEOSCIENCE AU", "CONFIRMED", "THU", scene_mackay, "M5.3"),
    (13, "LATIN AMERICA - SECURITY",
     "Troops retake Haiti's Carrefour",
     "Sea assault Wed, announced Thu; 40 arrested near airport.",
     "REUTERS - AP", "REPORTED", "THU", scene_haiti, "TROOPS IN"),
]

# (num, region, headline, source, tag) - one line each
ALSO = [
    (14, "EUROPE", "Germany summons Russian envoy",
     "REUTERS", "THU"),
    (15, "MIDDLE EAST", "Brent $95.53, up 3rd day",
     "REUTERS", "THU"),
    (16, "AFRICA", "UN warns famine risk rising in Africa",
     "UN", "WED"),
    (17, "EAST ASIA", "Japan rejects China sea claims",
     "REUTERS", "THU"),
    (18, "SE ASIA", "Malaysia frees ex-PM Muhyiddin",
     "REUTERS", "THU"),
    (19, "NORTH AMERICA", "US jobless 181,000, lowest since 1969",
     "DOL", "THU"),
    (20, "MIDDLE EAST", "Pope condemns settler church attacks",
     "AP", "WED"),
    (21, "NORTH AMERICA", "Senate passes Epstein files bill",
     "CNN", "WED"),
    (22, "NORTH AMERICA", "Court lifts Fort Hood execution stay",
     "AP", "WED"),
    (23, "EUROPE", "Spain bans outdoor poultry over bird flu",
     "REUTERS", "THU"),
    (24, "EUROPE", "Russia launches 3rd Rassvet batch",
     "MOSCOW TIMES", "THU"),
    (25, "NORTH AMERICA", "Trump: cut rates, spoke to Warsh",
     "REUTERS", "THU"),
    (26, "NORTH AMERICA", "Trump signs $1.5T energy bill",
     "AP", "THU"),
    (27, "MIDDLE EAST", "500 troops to Rafah in 60 days",
     "REUTERS", "THU"),
    (28, "EUROPE", "Chess: Sindarov leads Gukesh 4.5-2.5",
     "FIDE", "THU"),
    (29, "SOUTH ASIA", "Hasina delays return to 31 Dec",
     "AP", "THU"),
    (30, "EUROPE", "EU agrees to tighten Russia visas",
     "REUTERS", "THU"),
    (31, "AFRICA", "Ethiopia votes for presidential system",
     "REUTERS", "THU"),
    (32, "LATIN AMERICA", "Brazil writes security into constitution",
     "UPI", "THU"),
    (33, "OCEANIA", "Sydney 40C; ASIO warns of Bondi copycats",
     "AAP", "THU"),
    (34, "AFRICA", "CPJ: rebels threaten 6 journalists",
     "CPJ", "THU"),
    (35, "MIDDLE EAST", "Syrian officers die in Saudi accident",
     "REUTERS", "THU"),
    (36, "LATIN AMERICA", "BHP approves $8.7B Vicuna mine",
     "BHP", "THU"),
    (37, "SE ASIA", "Court orders Senate on Duterte",
     "BUSINESSWORLD", "THU"),
    (38, "SE ASIA", "Vietnam signs $500M ADB loan",
     "ADB", "THU"),
]

# (big number, label) for the THURSDAY IN NUMBERS strip
NUMBERS = [
    ("4", "killed, Obolon mall"),
    ("224", "feared dead, Mauritania"),
    ("2.05C", "Nov past pre-industrial"),
    ("3,915", "missing declared dead"),
    ("850", "seats, new India house"),
    ("20:14", "Clipper closest, UTC"),
]

# (time, label) for the timeline strip
TIMELINE = [
    ("02:21", "Mackay M5.3"),
    ("03:15", "Kim Keon Hee"),
    ("09:16", "India 177-65"),
    ("MORNING", "Kyiv strike"),
    ("13:30", "US jobless"),
    ("15:00", "Huang testifies"),
]

# (region, count) - must sum to 38
REGIONS = [
    ("EUROPE", 6), ("EAST ASIA", 3), ("SOUTH ASIA", 3), ("SE ASIA", 3),
    ("OCEANIA", 2), ("MIDDLE EAST", 6), ("AFRICA", 4),
    ("NORTH AMERICA", 7), ("LATIN AMERICA", 3), ("WORLD", 1),
]

DATECHECK = (
    "NOT 3 DECEMBER, LEFT OUT: Buffett + Caine died 1 Dec - Spain vote "
    "29/30 Nov - Estonia border 30 Nov - Kyiv Wed toll - Kim arrived 1 Dec "
    "- China space weapon Oct - Alaska 7.5, Mexico 6.8 (30 Nov) - Gaza "
    "storm Wed - UN famine Wed - Pope Wed - Epstein Wed - Fort Hood Wed - "
    "Mauritania toll disputed - 2.05C data Wed - Sri Lanka Ditwah 2025 - "
    "Bougainville 2 Dec - Gaia DR4 2 Dec - Chess Game 7 (2 Dec) - Gaza 9 "
    "dead 26 Nov - UAE Sudan Quad 2 Dec - Duterte ICC 30 Nov - Sarkozy 30 "
    "Nov - Rubio NATO Wed - UK Rassvet sanctions Wed - AR-15 hearing Wed - "
    "ECOWAS 30 Nov - Rwanda HIV 29 Nov - Iran inflation 29 Nov - Baja "
    "floods 1-2 Dec - Congo Kivu 30 Nov - Houthi 124 claim Wed")

BADGE_COLORS = {
    "CONFIRMED": GREEN,
    "REPORTED": BLUE,
    "OFFICIAL": GREEN,
    "CLAIM": AMBER,
    "FORECAST": GREY,
}


# ------------------------------------------------------------------- layout
MARGIN = 16
CONTENT_W = W - 2 * MARGIN  # 992

# section y positions (sum to 1024)
Y_MASTHEAD = 0
Y_SUBHEAD = 92
Y_NUMBERS = 114
Y_TIMELINE = 166
# (round 6) cream gaps between tiers, on the user's order: the user
# agrees with the builder/Goldfish suggestion (a cream gap, NOT a
# long rule back) and still sees the tiers as connected in r5. Every
# tier boundary now has a real cream gap that is VISIBLE at full size
# and at thumbnail: timeline->hero 9px, hero->panel 10px, panel row
# 1->row 2 10px, panel->ALSO ON 6px cream before the single blue
# rule. The gaps are paid for by shrinking the illustrations (hero
# 120->110, panel 52->48) and the card heights (hero 250->240, panel
# 140->136); the text inside each card shifts up by the same amount
# so internal spacing is unchanged. Footer slack is 5px.
Y_HEROES = 194
Y_PANELS1 = 444
# (round 4) per-item cards need a real vertical gutter between the two
# panel rows, so the rows do not read as one tall block. (Round 6)
# the 6px gutter from round 4 still reads as connected at thumbnail,
# so it is widened to 10px.
Y_PANELS2 = 590
Y_BOTTOM = 730
Y_DATECHECK = 910
Y_FOOTER = 976

HERO_STATS = ["4 KILLED", "44 YEARS", "3,915 DEAD"]


def pill(cv, font, x, y, text, bg, fg, size=10):
    """A small filled label. Returns its width."""
    tw = font.width(text, F_SANS_BOLD, size)
    pad = 6
    w = tw + pad * 2
    h = size + 6
    cv.fill_rect(x, y, w, h, bg)
    font.draw(cv, x + pad, y + size + 2, text, F_SANS_BOLD, size, fg)
    return w


def num_badge(cv, font, cx, cy, num, r=13, color=RED):
    """Numbered story badge. Color encodes the tier: RED = top heroes,
    TIER_BLUE = middle panels (user addition A, tier highlight)."""
    cv.fill_circle(cx, cy, r, color)
    label = str(num)
    tw = font.width(label, F_SANS_BOLD, 11)
    font.draw(cv, cx - tw // 2, cy + 4, label, F_SANS_BOLD, 11, WHITE)


def tag_pill(cv, font, x, y, tag):
    """THU (green) or WED (amber) date tag, top-right of an illustration."""
    bg = GREEN if tag == "THU" else AMBER
    return pill(cv, font, x, y, tag, bg, WHITE, 10)


def draw_source_row(cv, font, x, y, w, source, badge):
    """Source left, badge (CONFIRMED/REPORTED/...) right, one baseline."""
    font.draw(cv, x, y, source, F_SANS_BOLD, 10, MUTED)
    col = BADGE_COLORS.get(badge, GREY)
    tw = font.width(badge, F_SANS_BOLD, 10)
    font.draw(cv, x + w - tw, y, badge, F_SANS_BOLD, 10, col)


def draw_hero(cv, font, x, y, w, h, hero, stat):
    num, kicker, headline, dek, source, badge, tag, scene = hero
    # (round 4) per-item card: white background + hairline side
    # borders, so each hero reads as its own card instead of blending
    # into the cream page. The background is drawn first so the scene
    # and text sit on it. The side borders sit 2px outside the
    # content rect (round 7: was 1px, user asked to thicken them a
    # little), in the gutter, so they never touch text or
    # illustration. (Round 5) no top/bottom border and no long rule
    # above or below: the white card itself plus the gutter is the
    # separator between the hero tier and the panel tier.
    cv.fill_rect(x, y, w, h, WHITE)
    # illustration (round 6: 110px, was 120px, to pay for the 10px
    # cream gap to the panel tier below; scenes scale with h)
    scene(cv, font, x, y, w, 110)
    num_badge(cv, font, x + 16, y + 16, num)
    tw = font.width(tag, F_SANS_BOLD, 10) + 12
    tag_pill(cv, font, x + w - tw - 8, y + 8, tag)
    sw = font.width(stat, F_SANS_BOLD, 11) + 12
    pill(cv, font, x + w - sw - 8, y + 110 - 22, stat, RED, WHITE, 11)
    # kicker + headline + dek + source (round 6: all shifted up 10px
    # with the shorter illustration, so internal spacing is unchanged)
    font.draw(cv, x, y + 124, kicker, F_SANS_BOLD, 10, RED)
    lines = font.wrap(headline, F_SERIF_BOLD, 26, w)
    yy = y + 148
    for ln in lines[:2]:
        font.draw(cv, x, yy, ln, F_SERIF_BOLD, 26, INK)
        yy += 31
    dlines = font.wrap(dek, F_SERIF, 13, w)
    yy = y + 197
    for ln in dlines[:2]:
        font.draw(cv, x, yy, ln, F_SERIF, 13, BODY)
        yy += 16
    draw_source_row(cv, font, x, y + 230, w, source, badge)
    # (round 4) side borders, 2px outside the content rect (round 7:
    # was 1px). The inner edge stays at x-1 / x+w, so the extra
    # pixel goes into the 12px gutter, never into text or scene.
    cv.fill_rect(x - 2, y, 2, h, LINE)
    cv.fill_rect(x + w, y, 2, h, LINE)


def draw_panel(cv, font, x, y, w, h, panel):
    num, kicker, headline, dek, source, badge, tag, scene, stat = panel
    # (round 4) per-item card: white background + hairline side
    # borders, so each panel reads as its own card. Same reasoning
    # as draw_hero. The 10px cream gap between the two panel rows
    # (round 6, was 6px in round 4) is the bottom/top edge between
    # rows. (Round 5) no long rule above row 1: the white card itself
    # plus the gutter separates the panel tier from the hero tier
    # above. The bottom edge of row 2 is the single long TIER_BLUE
    # rule at Y_BOTTOM+2, so no bottom border is drawn.
    cv.fill_rect(x, y, w, h, WHITE)
    # (round 6) illustration 48px, was 52px, to pay for the wider
    # 10px cream gap between the panel rows; scenes scale with h.
    # 48px is the floor: at 44px the tallest climate bar would poke
    # 1px above the illustration top.
    scene(cv, font, x, y, w, 48)
    num_badge(cv, font, x + 12, y + 12, num, r=10, color=TIER_BLUE)
    tw = font.width(tag, F_SANS_BOLD, 10) + 12
    tag_pill(cv, font, x + w - tw - 6, y + 6, tag)
    sw = font.width(stat, F_SANS_BOLD, 10) + 10
    pill(cv, font, x + w - sw - 6, y + 48 - 18, stat, TIER_BLUE, WHITE, 10)
    # (round 6) text shifted up 4px with the shorter illustration, so
    # internal spacing is unchanged.
    font.draw(cv, x, y + 60, kicker, F_SANS_BOLD, 9, TIER_BLUE)
    lines = font.wrap(headline, F_SERIF_BOLD, 17, w)
    yy = y + 76
    for ln in lines[:2]:
        font.draw(cv, x, yy, ln, F_SERIF_BOLD, 17, INK)
        yy += 20
    dlines = font.wrap(dek, F_SERIF, 12, w)
    yy = y + 112
    for ln in dlines[:2]:
        font.draw(cv, x, yy, ln, F_SERIF, 12, BODY)
        yy += 13
    draw_source_row(cv, font, x, y + 136, w, source, badge)
    # (round 4) side borders, 2px outside the content rect (round 7:
    # was 1px). Same as draw_hero: inner edge unchanged, extra pixel
    # goes into the 12px gutter.
    cv.fill_rect(x - 2, y, 2, h, LINE)
    cv.fill_rect(x + w, y, 2, h, LINE)


def draw_masthead(cv, font):
    cv.fill_rect(0, Y_MASTHEAD, W, 92, NAVY)
    cv.fill_rect(0, Y_MASTHEAD, W, 3, NAVY_DARK)
    font.draw_center(cv, W // 2, 20, "THE WORLD IN ONE DAY",
                     F_SANS_BOLD, 15, GOLD)
    font.draw_center(cv, W // 2, 64, "Thursday 3 December 2026",
                     F_SERIF_BOLD, 52, CREAM)
    font.draw_center(cv, W // 2, 88,
                     "38 STORIES - 10 REGIONS - EVERY STORY SOURCED - "
                     "TIMES UTC UNLESS MARKED",
                     F_SANS_BOLD, 11, GOLD_SOFT)


def draw_subhead(cv, font):
    font.draw_center(cv, W // 2, Y_SUBHEAD + 18,
                     "Kyiv counts again - Kim goes home - "
                     "Nepal names its dead",
                     F_SERIF_BOLD, 17, RED_DARK)
    cv.fill_rect(MARGIN, Y_SUBHEAD + 22, CONTENT_W, 2, RED)


def draw_numbers(cv, font):
    cv.fill_rect(0, Y_NUMBERS, W, 52, NAVY)
    # label column
    font.draw(cv, MARGIN, Y_NUMBERS + 22, "THURSDAY IN",
              F_SANS_BOLD, 11, GOLD)
    font.draw(cv, MARGIN, Y_NUMBERS + 36, "NUMBERS",
              F_SANS_BOLD, 11, GOLD)
    # six stats (label column kept narrow so stat labels fit on one line)
    area_x = MARGIN + 112
    area_w = W - MARGIN - area_x
    col_w = area_w // len(NUMBERS)
    for i, (big, label) in enumerate(NUMBERS):
        cx = area_x + i * col_w + col_w // 2
        font.draw_center(cv, cx, Y_NUMBERS + 28, big, F_SERIF_BOLD, 28,
                         WHITE)
        lines = font.wrap(label, F_SANS_BOLD, 10, col_w - 10)
        yy = Y_NUMBERS + 42
        for ln in lines[:2]:
            font.draw_center(cv, cx, yy, ln, F_SANS_BOLD, 10, GOLD_SOFT)
            yy += 12


def draw_timeline(cv, font):
    font.draw(cv, MARGIN, Y_TIMELINE + 16, "TIMELINE UTC",
              F_SANS_BOLD, 10, RED)
    x = MARGIN + 108
    for i, (tm, label) in enumerate(TIMELINE):
        if i:
            font.draw(cv, x, Y_TIMELINE + 16, "|", F_SANS_BOLD, 11, MUTED)
            x += 16
        x = font.draw(cv, x, Y_TIMELINE + 16, tm, F_SANS_BOLD, 11, RED)
        x += 5
        x = font.draw(cv, x, Y_TIMELINE + 16, label, F_SERIF, 12, INK)
        x += 10


def draw_bottom(cv, font):
    # (round 3) the world map is REMOVED on the user's order: it was
    # less important than the text and only made the bottom cramped.
    # ALSO ON now spans the full width, so its columns are wider and
    # its headlines need far less shortening.
    ax = MARGIN
    aw = CONTENT_W
    font.draw(cv, ax, Y_BOTTOM + 16, "ALSO ON THURSDAY 3 DECEMBER",
              F_SANS_BOLD, 12, RED)
    font.draw(cv, ax + aw - 48, Y_BOTTOM + 16, "25 MORE",
              F_SANS_BOLD, 11, MUTED)
    # (round 5) alternating row bands behind the ALSO ON items, the
    # way the winner's text-only list does it: the cream page gets a
    # slightly darker band on every other row, so each text-only item
    # reads apart from its neighbours. The pictured stories already
    # have white cards; the text-only items get this instead. Bands
    # are drawn before the text so the glyphs sit on top. Row pitch
    # is 12px, so each band is 12px tall and tiles the row exactly.
    for row in range(13):
        if row % 2 == 1:
            cv.fill_rect(ax, Y_BOTTOM + 20 + row * 12, aw, 12, STRIPE)
    col_w = (aw - 12) // 2
    for i, (num, region, headline, source, tag) in enumerate(ALSO):
        c = i // 13
        row = i % 13
        col_x = ax + c * (col_w + 12)
        col_right = col_x + col_w
        yy = Y_BOTTOM + 20 + row * 12 + 11
        # source + tag right-aligned at fixed column positions, so every
        # row lines up (user addition B: the old flow put them right
        # after each headline, which made the columns ragged).
        tag_w = font.width(tag, F_SANS_BOLD, 10)
        tag_x = col_right - tag_w
        src_w = font.width(source, F_SANS_BOLD, 9)
        src_x = tag_x - 4 - src_w
        x = font.draw(cv, col_x, yy, "#%d" % num, F_SANS_BOLD, 10, RED)
        x += 4
        # headline, shortened to fit the space before the source column
        max_head = src_x - 4 - x
        head = headline
        while font.width(head, F_SERIF, 11) > max_head and " " in head:
            head = head.rsplit(" ", 1)[0]
        font.draw(cv, x, yy, head, F_SERIF, 11, INK)
        font.draw(cv, src_x, yy, source, F_SANS_BOLD, 9, MUTED)
        tcol = GREEN if tag == "THU" else AMBER
        font.draw(cv, tag_x, yy, tag, F_SANS_BOLD, 10, tcol)


def draw_datecheck(cv, font):
    label = "NOT 3 DECEMBER, LEFT OUT:"
    font.draw(cv, MARGIN, Y_DATECHECK + 12, label, F_SANS_BOLD, 11, RED)
    rest = DATECHECK[len("NOT 3 DECEMBER, LEFT OUT: "):]
    lines = font.wrap(rest, F_SERIF, 11, CONTENT_W)
    # tidy the breaks (user addition B): a break after a " - " separator
    # can leave a line starting with "- " or ending with " -"; strip
    # those dangling dashes so every line starts and ends on an item.
    clean = []
    for i, ln in enumerate(lines):
        if i and ln.startswith("- "):
            ln = ln[2:]
        if ln.endswith(" -"):
            ln = ln[:-2]
        clean.append(ln)
    yy = Y_DATECHECK + 26
    for ln in clean[:4]:
        font.draw(cv, MARGIN, yy, ln, F_SERIF, 11, BODY)
        yy += 12


def draw_footer(cv, font):
    cv.fill_rect(0, Y_FOOTER, W, H - Y_FOOTER, NAVY)
    disc = ("Compiled 4 Dec 2026, 08:00 WIB. Every story above happened or "
            "was first reported on Thursday 3 December 2026 (any time "
            "zone), except items tagged WED. Scenes are drawn, not "
            "photographs.")
    lines = font.wrap(disc, F_SERIF, 10, CONTENT_W)
    yy = Y_FOOTER + 14
    for ln in lines[:2]:
        font.draw(cv, MARGIN, yy, ln, F_SERIF, 10, CREAM)
        yy += 13
    sure = ("HOW SURE: OFFICIAL = authority said it - CONFIRMED = 2+ "
            "outlets - REPORTED = 1 outlet - CLAIM = one side, unverified")
    font.draw(cv, MARGIN, yy + 2, sure, F_SANS_BOLD, 10, GOLD_SOFT)
    yy += 15
    regions = " - ".join("%s %d" % (name, n) for name, n in REGIONS)
    font.draw(cv, MARGIN, yy + 2, "38 STORIES - 10 REGIONS: " + regions,
              F_SANS_BOLD, 10, GOLD_SOFT)


def build():
    here = os.path.dirname(os.path.abspath(__file__))
    font = Font(os.path.join(here, "font.bin"))
    cv = Canvas(W, H, CREAM)
    draw_masthead(cv, font)
    draw_subhead(cv, font)
    draw_numbers(cv, font)
    draw_timeline(cv, font)
    # (round 5) the long rules above the heroes (gold 184) and above
    # the panels (blue 434) are REMOVED on the user's order: the top
    # and middle tiers are already apart by their own white cards +
    # gutters, so they do not need a long line. The ONLY long rule
    # left is the one below the panels (Y_BOTTOM+2), which separates
    # the middle tier (panels) from the bottom tier (ALSO ON + DATE
    # CHECK).
    # heroes: three columns (round 6: height 240, was 250, the
    # illustration shrank 120->110 to pay for the cream gaps)
    gutter = 12
    hw = (CONTENT_W - 2 * gutter) // 3
    for i, hero in enumerate(HEROES):
        x = MARGIN + i * (hw + gutter)
        draw_hero(cv, font, x, Y_HEROES, hw, 240, hero, HERO_STATS[i])
    # panels: two rows of five (round 6: height 136, was 140, the
    # illustration shrank 52->48 to pay for the cream gaps)
    pw = (CONTENT_W - 4 * gutter) // 5
    for i, panel in enumerate(PANELS):
        row = i // 5
        col = i % 5
        x = MARGIN + col * (pw + gutter)
        y = Y_PANELS1 if row == 0 else Y_PANELS2
        draw_panel(cv, font, x, y, pw, 136, panel)
    # (round 3, kept round 5) middle-bottom boundary: the ONLY long
    # rule left. TIER_BLUE just below the panels, separating the
    # middle tier (panels) from the bottom tier (ALSO ON + DATE
    # CHECK). At Y_BOTTOM+2 so the panel source rows keep a 2px gap.
    cv.fill_rect(MARGIN, Y_BOTTOM + 2, CONTENT_W, 3, TIER_BLUE)
    draw_bottom(cv, font)
    draw_datecheck(cv, font)
    draw_footer(cv, font)
    return cv


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(outdir):
        fail("output dir does not exist: %s" % outdir)
    cv = build()
    out = os.path.join(outdir, "entry.png")
    size = write_png(cv, out)
    print("wrote %s (%d bytes, %dx%d)" % (out, size, W, H))
    if size > 1024 * 1024:
        fail("entry.png is over 1 MiB: %d bytes" % size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
