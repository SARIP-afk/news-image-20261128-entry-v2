#!/usr/bin/env python3
"""news-image-20261128 v2: one 1024x1024 PNG summing up Sat 28 Nov 2026.

Pure stdlib (zlib/struct/os). No network, no randomness, no clock.
Writes $MAKEFUN_OUTPUT_DIR/entry.png (default: out/entry.png).
72 stories: 3 heroes + 66 tiles (6x11 grid) + 3 footer items.
Denser than v1 (60 stories) at the same type sizes, so legibility at
~300px does not regress; only whitespace shrinks.
All facts sourced in FACTS.md; audit in AUDIT.md (72 verified).
"""
import os
import struct
import zlib

W = H = 1024

# ---- palette ----
CREAM = (247, 241, 227)
PAPER = (255, 253, 246)
NAVY = (18, 35, 61)
STEEL = (30, 60, 90)
GOLD = (232, 184, 75)
INK = (24, 28, 34)
GREY = (110, 112, 118)
WHITE = (255, 255, 255)

REGIONS = {
    "MIDDLE EAST": (163, 51, 39),
    "ASIA-PACIFIC": (29, 78, 137),
    "EUROPE": (39, 105, 75),
    "AMERICAS": (138, 109, 27),
    "AFRICA": (156, 74, 26),
    "SCIENCE": (75, 58, 107),
    "SPORT": (20, 85, 90),
}


class Board:
    """A plain RGB canvas with rect/line/text primitives."""

    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.buf = bytearray(w * h * 3)
        self.box(0, 0, w, h, bg)

    def dot(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i], self.buf[i + 1], self.buf[i + 2] = c

    def box(self, x, y, w, h, c):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(c) * (x1 - x0)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            self.buf[base:base + (x1 - x0) * 3] = row

    def frame(self, x, y, w, h, c, t=1):
        self.box(x, y, w, t, c)
        self.box(x, y + h - t, w, t, c)
        self.box(x, y, t, h, c)
        self.box(x + w - t, y, t, h, c)

    def tri(self, ax, ay, bx, by, cx, cy, c):
        lo, hi = sorted([ay, by, cy])[0], sorted([ay, by, cy])[2]
        for yy in range(lo, hi + 1):
            xs = []
            for (px, py, qx, qy) in ((ax, ay, bx, by), (bx, by, cx, cy),
                                     (cx, cy, ax, ay)):
                if py == qy:
                    continue
                if min(py, qy) <= yy <= max(py, qy):
                    xs.append(px + (yy - py) * (qx - px) / (qy - py))
            if len(xs) >= 2:
                for xx in range(int(min(xs)), int(max(xs)) + 1):
                    self.dot(xx, yy, c)

    def seg(self, x0, y0, x1, y1, c, t=3):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            xx = x0 + (x1 - x0) * s // steps
            yy = y0 + (y1 - y0) * s // steps
            self.box(xx - t // 2, yy - t // 2, t, t, c)

    def text(self, x, y, s, scale, c):
        cx = x
        for ch in s:
            g = GLYPHS.get(ch, GLYPHS[" "])
            for r in range(7):
                row = g[r]
                for cc in range(5):
                    if row[cc] == "1":
                        self.box(cx + cc * scale, y + r * scale,
                                 scale, scale, c)
            cx += 6 * scale

    def text_c(self, y, s, scale, c, cx):
        self.text(cx - text_w(s, scale) // 2, y, s, scale, c)


def text_w(s, scale):
    return len(s) * 6 * scale - scale


def wrap(s, max_chars):
    lines, cur = [], ""
    for w in s.split(" "):
        if cur and len(cur) + 1 + len(w) > max_chars:
            lines.append(cur)
            cur = w
        elif cur:
            cur = cur + " " + w
        else:
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---- 5x7 bitmap font (own table; all text is uppercase) ----
GLYPHS = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "3": ["11111", "00010", "00100", "00010", "00001", "10001", "01110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    ",": ["00000", "00000", "00000", "00000", "01100", "00100", "01000"],
    "'": ["00100", "00100", "01000", "00000", "00000", "00000", "00000"],
    "-": ["00000", "00000", "00000", "01110", "00000", "00000", "00000"],
    ":": ["00000", "01100", "01100", "00000", "01100", "01100", "00000"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "%": ["11001", "11010", "00010", "00100", "01000", "01011", "10011"],
    "$": ["00100", "01111", "10100", "01110", "00101", "11110", "00100"],
    "&": ["01100", "10010", "10100", "01000", "10101", "10010", "01101"],
    "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
    "?": ["01110", "10001", "00001", "00110", "00100", "00000", "00100"],
    "(": ["00010", "00100", "01000", "01000", "01000", "00100", "00010"],
    ")": ["01000", "00100", "00010", "00010", "00010", "00100", "01000"],
    "+": ["00000", "00100", "00100", "01110", "00100", "00100", "00000"],
    "|": ["00100", "00100", "00100", "00100", "00100", "00100", "00100"],
}

# ---- story data: 3 heroes + 66 tiles + 3 footer = 72 stories ----
# Tile headlines wrap to <= 3 lines at 13 chars; heroes <= 3 at 16.
# Sources are listed in FACTS.md. All events 28 Nov 2026 (any timezone)
# or late 27 Nov first reported in the overnight 28-Nov cycle.

HEROES = [
    {"tag": "AUSTRALIA  |  ELECTION", "accent": REGIONS["ASIA-PACIFIC"],
     "panel": NAVY, "glyph": "ballot",
     "head": "VICTORIA SWEEPS LABOR OUT AFTER 12 YEARS",
     "sub": "WILSON TO BE PREMIER"},
    {"tag": "USA  |  EARTHQUAKE", "accent": REGIONS["AMERICAS"],
     "panel": (20, 85, 90), "glyph": "quake",
     "head": "M5.0 QUAKE RATTLES LOS ANGELES",
     "sub": "BIGGEST QUAKE SINCE 2014"},
    {"tag": "TAIWAN  |  ELECTION", "accent": REGIONS["ASIA-PACIFIC"],
     "panel": (122, 31, 26), "glyph": "plane",
     "head": "TAIWAN VOTES AS CHINA SENDS WARPLANES",
     "sub": "DPP DOUBLES ITS SEATS"},
]

# (region, headline, tag) — tag <= 10 chars so it fits the tile footer.
TILES = [
    # Middle East (7)
    ("MIDDLE EAST", "US DISABLES SHIP IN IRAN BLOCKADE", "GULF"),
    ("MIDDLE EAST", "IRAN TO IRAQ: SHUN US MEDDLING", "IRAN"),
    ("MIDDLE EAST", "8 NATIONS: PA MUST VOTE BY 2027", "PALESTINE"),
    ("MIDDLE EAST", "MSF: 2 STAFF KILLED IN GAZA STRIKE", "GAZA"),
    ("MIDDLE EAST", "IDF SAYS 10 HAMAS MEN KILLED", "GAZA"),
    ("MIDDLE EAST", "RIYADH STOPS HOUTHI MISSILE", "SAUDI"),
    ("MIDDLE EAST", "IRAN USED STARLINK IN ATTACKS", "IRAN"),
    # Asia-Pacific (10)
    ("ASIA-PACIFIC", "SCHOOL BLAST KILLS 7 IN AFGHANISTAN", "KUNAR"),
    ("ASIA-PACIFIC", "PAKISTAN BUILDING TOLL HITS 13", "PAKISTAN"),
    ("ASIA-PACIFIC", "PAKISTAN BACKS SAUDI VS HOUTHIS", "SAUDI"),
    ("ASIA-PACIFIC", "LEBANON: PLAN TO KEEP UN TROOPS ON", "LEBANON"),
    ("ASIA-PACIFIC", "INDIA: INFLATION MAY PICK UP SOON", "INDIA"),
    ("ASIA-PACIFIC", "MEITUAN Q3 SALES UP 21.6%", "CHINA"),
    ("ASIA-PACIFIC", "CONGRESS PROBES NVIDIA CHIP SALES", "CHIPS"),
    ("ASIA-PACIFIC", "LYON DROPPED AFTER 13 YEARS", "CRICKET"),
    ("ASIA-PACIFIC", "ZELENSKYY QUERIES TRUMP PUTIN FRIEND", "UKRAINE"),
    ("ASIA-PACIFIC", "MYANMAR STRIKE KILLS 30 AT SCHOOL", "MYANMAR"),
    # Europe (12)
    ("EUROPE", "SPAIN VOTES SUNDAY, RIGHT LEADS POLLS", "SPAIN"),
    ("EUROPE", "FRANCE PROTESTS DRAW 44,500", "FRANCE"),
    ("EUROPE", "ALBANIA CLASHES OVER RAMA RULE", "ALBANIA"),
    ("EUROPE", "14 DEAD ON MIGRANT BOAT OFF SPAIN", "CANARIES"),
    ("EUROPE", "DE COS TAPPED TO LEAD ECB IN 2027", "ECB"),
    ("EUROPE", "RUSSIA: 162 DRONES AT UKRAINE", "UKRAINE"),
    ("EUROPE", "KYIV OFFERS BLACK SEA GRAIN TRUCE", "UKRAINE"),
    ("EUROPE", "MOSCOW CLAIMS 1,246 DRONES DOWNED", "RUSSIA"),
    ("EUROPE", "ITALY WARNS KYIV ON LIBYA STRIKES", "ITALY"),
    ("EUROPE", "UK MIGRATION LOWEST SINCE 1997", "UK"),
    ("EUROPE", "GREECE RESCUES 41 MIGRANTS", "GREECE"),
    ("EUROPE", "GERMANY PASSES RECORD BUDGET", "BERLIN"),
    # Americas (18)
    ("AMERICAS", "BLACK FRIDAY: AI STEERS SHOPPERS", "RETAIL"),
    ("AMERICAS", "ONLINE BLACK FRIDAY SALES $13.1B", "RETAIL"),
    ("AMERICAS", "STOCKS BEST THANKSGIVING WEEK", "MARKETS"),
    ("AMERICAS", "S&P UP 1.6% IN SHORT SESSION", "MARKETS"),
    ("AMERICAS", "ANTHROPIC JUMPS 11% PAST $83", "AI"),
    ("AMERICAS", "BITCOIN SLIPS BELOW $60,000", "CRYPTO"),
    ("AMERICAS", "BIGGEST US BANK FAILURE SINCE 2024", "BANK"),
    ("AMERICAS", "FDIC: BANK FAILURE COSTS $1.83B", "FDIC"),
    ("AMERICAS", "MACY'S 100TH PARADE AFTER STORM", "NYC"),
    ("AMERICAS", "PUERTO RICO: 8,000 PROTEST POWER BILLS", "SAN JUAN"),
    ("AMERICAS", "LA SCHOOLS BLOCK GOOGLE AI TOOLS", "LA"),
    ("AMERICAS", "QUEBEC BAN UPHELD BY TOP COURT", "CANADA"),
    ("AMERICAS", "SUPREME COURT TO RULE ON GUN BANS", "USA"),
    ("AMERICAS", "PILOT ASKS JUSTICES FOR SEAPLANE", "ALASKA"),
    ("AMERICAS", "STEELERS BEAT BRONCOS 27-5", "NFL"),
    ("AMERICAS", "NO. 2 UTAH ROUTS WVU TO 12-0", "NCAAF"),
    ("AMERICAS", "SHEINBAUM HOPES FOR US TRADE DEAL", "MEXICO"),
    ("AMERICAS", "HONDURAS BUS CRASH KILLS 9", "HONDURAS"),
    # Africa (2)
    ("AFRICA", "KENYA CULT CHIEF GUILTY OF 123 DEATHS", "KENYA"),
    ("AFRICA", "BURHAN VOWS TO FIGHT ON IN SUDAN", "SUDAN"),
    # Science (2)
    ("SCIENCE", "EPA: NO LEAD IN AIR AFTER IOWA BLAST", "IOWA"),
    ("SCIENCE", "HACKERS BREACH AIR FORCE CLOUD", "CYBER"),
    # Sport (15)
    ("SPORT", "MALININ WINS NHK TROPHY AT 305.31", "SKATING"),
    ("SPORT", "SHIN UPSETS CHIBA TO WIN NHK WOMEN", "SKATING"),
    ("SPORT", "HASE, VOLODIN WIN NHK PAIRS GOLD", "SKATING"),
    ("SPORT", "USC BAND BANNED FROM UCLA GAME", "NCAAF"),
    ("SPORT", "OHIO STATE ROUTS MICHIGAN 45-0", "NCAAF"),
    ("SPORT", "AUBURN STUNS NO. 6 ALABAMA 30-23", "NCAAF"),
    ("SPORT", "USC ROUTS UCLA 45-10", "NCAAF"),
    ("SPORT", "MAN UTD HUMBLED 4-0 BY BRENTFORD", "EPL"),
    ("SPORT", "REAL MADRID LOSE 2-1 TO ALAVES", "LA LIGA"),
    ("SPORT", "RUSSELL TAKES QATAR GP POLE", "F1"),
    ("SPORT", "KABAYEL KEEPS WBC CROWN", "BOXING"),
    ("SPORT", "MEXICO WOMEN REACH WORLD CUP", "WWC 2027"),
    ("SPORT", "CANADA WOMEN QUALIFY FOR WORLD CUP", "WWC 2027"),
    ("SPORT", "ZINGAS, KOLESNIK WIN ICE DANCE", "SKATING"),
    ("SPORT", "LEEDS BEAT COVENTRY 3-0", "EFL"),
]

FOOTER = [
    "OPEC+ MEETS SUNDAY ON OUTPUT",
    "IRAN RIAL HITS RECORD LOW",
    "THAI CAMBODIA CEASEFIRE HOLDS",
]


# ---- hero icons, drawn small to fit the 36px icon band ----
def draw_ballot(b, cx, cy):
    b.box(cx - 9, cy - 17, 18, 15, WHITE)
    b.seg(cx - 6, cy - 10, cx - 2, cy - 6, GOLD, 3)
    b.seg(cx - 2, cy - 6, cx + 7, cy - 15, GOLD, 3)
    b.box(cx - 23, cy - 1, 46, 17, GOLD)
    b.box(cx - 23, cy - 1, 46, 3, WHITE)
    b.box(cx - 10, cy + 2, 20, 2, NAVY)


def draw_quake(b, cx, cy):
    pts = [(-27, 1), (-18, -10), (-10, 7), (-1, -11),
           (7, 6), (15, -8), (27, 0)]
    for i in range(len(pts) - 1):
        x0, y0 = pts[i]
        x1, y1 = pts[i + 1]
        b.seg(cx + x0, cy + y0, cx + x1, cy + y1, GOLD, 3)
    b.box(cx - 24, cy + 6, 11, 10, WHITE)
    b.box(cx - 24, cy + 6, 11, 2, GOLD)
    b.box(cx + 13, cy + 6, 11, 10, WHITE)
    b.box(cx + 13, cy + 6, 11, 2, GOLD)


def draw_plane(b, cx, cy):
    b.tri(cx - 6, cy - 2, cx + 6, cy - 2, cx - 1, cy - 12, GOLD)
    b.tri(cx - 6, cy + 2, cx + 6, cy + 2, cx - 1, cy + 12, GOLD)
    b.box(cx - 20, cy - 3, 32, 6, WHITE)
    b.tri(cx + 12, cy - 3, cx + 12, cy + 3, cx + 25, cy, WHITE)
    b.box(cx - 23, cy - 10, 3, 7, GOLD)
    b.box(cx - 29, cy - 6, 6, 1, WHITE)
    b.box(cx - 29, cy + 5, 6, 1, WHITE)


ICON_DRAW = {"ballot": draw_ballot, "quake": draw_quake, "plane": draw_plane}


# ---- layout (all y in px; derived values asserted in main) ----
MAST_H = 54
HERO_Y, HERO_H, HERO_W, HERO_GAP = 63, 142, 326, 8
LABEL_Y = 209
GRID_X, GRID_Y = 15, 227
TILE_W, TILE_H, TILE_GX, TILE_GY = 159, 66, 8, 3
FOOT_Y = 983


def compose(b):
    # masthead: 54px navy + 3px gold rule
    b.box(0, 0, W, MAST_H, NAVY)
    b.box(0, MAST_H, W, 3, GOLD)
    b.text_c(2, "THE WORLD IN ONE DAY", 5, WHITE, W // 2)
    b.text_c(39, "SATURDAY 28 NOVEMBER 2026  -  72 STORIES", 2, GOLD, W // 2)

    # heroes: 3 across, 140px tall
    for i, h in enumerate(HEROES):
        x = 16 + i * (HERO_W + HERO_GAP)
        y = HERO_Y
        b.box(x, y, HERO_W, HERO_H, PAPER)
        b.frame(x, y, HERO_W, HERO_H, NAVY, 2)
        b.box(x, y, HERO_W, 20, h["accent"])
        b.text_c(y + 4, h["tag"], 2, WHITE, x + HERO_W // 2)
        b.box(x, y + 20, HERO_W, 34, h["panel"])
        ICON_DRAW[h["glyph"]](b, x + HERO_W // 2, y + 37)
        lines = wrap(h["head"], 16)[:3]
        yy = y + 56
        for ln in lines:
            b.text(x + 12, yy, ln, 3, INK)
            yy += 23
        b.text(x + 12, y + 126, h["sub"], 2, GREY)

    # section label with rule lines that stop clear of the text
    label = "AROUND THE WORLD  -  66 MORE STORIES"
    lw = text_w(label, 2)
    lx = (W - lw) // 2
    b.box(16, LABEL_Y + 6, lx - 16 - 16, 2, NAVY)
    b.box(lx + lw + 16, LABEL_Y + 6, W - 16 - (lx + lw + 16), 2, NAVY)
    b.text(lx, LABEL_Y, label, 2, NAVY)

    # tile grid: 6 cols x 11 rows, 159x66 tiles
    for idx, (region, headline, tag) in enumerate(TILES):
        col, row = idx % 6, idx // 6
        x = GRID_X + col * (TILE_W + TILE_GX)
        y = GRID_Y + row * (TILE_H + TILE_GY)
        b.box(x, y, TILE_W, TILE_H, PAPER)
        b.frame(x, y, TILE_W, TILE_H, NAVY, 1)
        b.box(x, y, TILE_W, 6, REGIONS[region])
        lines = wrap(headline, 13)[:3]
        yy = y + 6
        for ln in lines:
            b.text(x + 5, yy, ln, 2, INK)
            yy += 15
        b.box(x + 5, y + 52, 8, 8, REGIONS[region])
        b.text(x + 17, y + 51, tag, 2, GREY)

    # footer: 43px navy + 3px gold rule; sources folded into line 2
    b.box(0, FOOT_Y, W, H - FOOT_Y, NAVY)
    b.box(0, FOOT_Y, W, 3, GOLD)
    head1 = "ALSO TODAY: "
    rest1 = FOOTER[0] + "  |  " + FOOTER[1]
    b.text(16, FOOT_Y + 6, head1, 2, GOLD)
    b.text(16 + text_w(head1, 2), FOOT_Y + 6, rest1, 2, WHITE)
    b.text(16, FOOT_Y + 22, FOOTER[2], 2, WHITE)
    tail = "  -  SOURCES: REUTERS, AP AND OTHERS"
    b.text(16 + text_w(FOOTER[2], 2), FOOT_Y + 22, tail, 2, GOLD)


def encode_png(b):
    raw = bytearray()
    for y in range(b.h):
        raw.append(0)
        raw += b.buf[y * b.w * 3:(y + 1) * b.w * 3]

    def chunk(typ, data):
        out = struct.pack(">I", len(data)) + typ + data
        return out + struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", b.w, b.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


def check_layout():
    assert len(HEROES) == 3 and len(TILES) == 66 and len(FOOTER) == 3
    assert GRID_Y + 11 * TILE_H + 10 * TILE_GY == FOOT_Y
    assert GRID_X + 6 * TILE_W + 5 * TILE_GX <= W - 15
    for region, headline, tag in TILES:
        assert region in REGIONS, headline
        lines = wrap(headline, 13)
        assert len(lines) <= 3, headline
        assert all(len(ln) <= 13 for ln in lines), headline
        assert len(tag) <= 10, tag
    for h in HEROES:
        lines = wrap(h["head"], 16)
        assert len(lines) <= 3, h["head"]
        assert all(len(ln) <= 16 for ln in lines), h["head"]
        assert text_w(h["tag"], 2) <= HERO_W - 4, h["tag"]
        assert text_w(h["sub"], 2) <= HERO_W - 24, h["sub"]
    line1 = "ALSO TODAY: " + FOOTER[0] + "  |  " + FOOTER[1]
    assert text_w(line1, 2) <= W - 32, line1
    line2 = FOOTER[2] + "  -  SOURCES: REUTERS, AP AND OTHERS"
    assert text_w(line2, 2) <= W - 32, line2


def main():
    check_layout()
    b = Board(W, H, CREAM)
    compose(b)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    data = encode_png(b)
    with open(os.path.join(out, "entry.png"), "wb") as f:
        f.write(data)
    print("wrote %s/entry.png %d bytes" % (out, len(data)))


if __name__ == "__main__":
    main()
