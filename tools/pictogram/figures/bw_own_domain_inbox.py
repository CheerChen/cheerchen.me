"""Bitwarden cleanup post, Appendix I: per-site addresses on your own domain, hosted by iCloud+, read over IMAP."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pictogram import *  # noqa: E402,F403

OUT = "content/posts/bitwarden-cleanup-grok-bot-icloud-imap/own-domain-inbox.svg"
ICONS = Path(__file__).resolve().parents[1] / "icons"


def brand_icon(name, x, y, size, color):
    """Draw a Simple Icons glyph (24x24 viewBox) at (x, y) scaled to `size`."""
    d = re.search(r' d="([^"]+)"', (ICONS / f"{name}.svg").read_text()).group(1)
    k = size / 24
    return f'<path transform="translate({x},{y}) scale({k:.4f})" d="{d}" fill="{color}"/>'


def box(x, y, w, h, fill=WHITE, rx=12, stroke_w=3, dashed=False):
    dash = ' stroke-dasharray="6,6"' if dashed else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{stroke_w}"{dash}/>'


def card(x, y, w, h, title, sub, fill=WHITE, dashed=False):
    cx = x + w / 2
    s = box(x, y, w, h, fill=fill, dashed=dashed)
    s += f'<text x="{cx}" y="{y + 31}" class="h" text-anchor="middle">{title}</text>'
    s += f'<text x="{cx}" y="{y + 54}" class="s" text-anchor="middle">{sub}</text>'
    return s


def head(x1, y1, x2, y2, color):
    ang = math.atan2(y2 - y1, x2 - x1)
    hl = 10
    p1 = (x2 - hl * math.cos(ang - 0.45), y2 - hl * math.sin(ang - 0.45))
    p2 = (x2 - hl * math.cos(ang + 0.45), y2 - hl * math.sin(ang + 0.45))
    return (f'<path d="M{p1[0]:.1f},{p1[1]:.1f} L{x2:.1f},{y2:.1f} L{p2[0]:.1f},{p2[1]:.1f}" '
            f'fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')


def path(pts, color=INK, dashed=False, arrowhead=True):
    dash = ' stroke-dasharray="5,5"' if dashed else ""
    s = (f'<path d="{poly(pts)}" fill="none" stroke="{color}" stroke-width="3" '
         f'stroke-linecap="round" stroke-linejoin="round"{dash}/>')
    if arrowhead:
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        s += head(x1, y1, x2, y2, color)
    return s


b = ['<text x="600" y="56" class="title" text-anchor="middle">One Address per Site on Your Own Domain</text>']

# Column 1: websites, one address each
b.append(panel(40, 86, 250, 380, "WEBSITES", GREEN))
SITES = [
    ("rakuten", "#BF0000", "Rakuten", "rkt-k3p@&lt;domain&gt;"),
    ("uniqlo", "#FF0000", "UNIQLO", "unq-7xq@&lt;domain&gt;"),
    ("starbucks", "#006241", "Starbucks", "sbx-m2d@&lt;domain&gt;"),
]
for i, (icon, color, name, addr) in enumerate(SITES):
    y = 140 + i * 90
    b.append(box(56, y, 218, 72))
    b.append(brand_icon(icon, 70, y + 18, 36, color))
    b.append(f'<text x="118" y="{y + 31}" class="h">{name}</text>')
    b.append(f'<text x="118" y="{y + 54}" class="s">{addr}</text>')

# Column 2: the domain you own
b.append(panel(320, 86, 260, 380, "YOUR DOMAIN", INK))
b.append(card(340, 140, 220, 72, "MX → iCloud+", "mail for every address", fill=LGREEN))
b.append(card(340, 230, 220, 72, "SPF · DKIM · DMARC", "p=none, no rua"))
b.append(card(340, 320, 220, 72, "Auto-renew + alert", "never let it expire", fill=LYELLOW))

# Column 3: replaceable mail host
b.append(panel(610, 86, 250, 380, "MAIL HOST", INK))
b.append(brand_icon("icloud", 780, 100, 52, "#3693F3"))
b.append(card(630, 160, 210, 72, "iCloud+ catch-all", "“Allow all” on", fill=LGREEN))
b.append(card(630, 260, 210, 72, "IMAP", "app password"))
b.append(card(630, 360, 210, 72, "Other mail host", "swap MX, keep addresses", dashed=True))

# Column 4: local agent
b.append(panel(890, 86, 270, 380, "LOCAL MAC", GREEN))
b.append(card(910, 260, 230, 72, "otp script", "search TO + since", fill=LGREEN))
b.append(card(910, 370, 230, 72, "Agent", "fills the code"))

# Arrows: sites -> MX
b.append(path([(274, 176), (338, 176)]))
b.append(path([(274, 266), (304, 266), (304, 176)], arrowhead=False))
b.append(path([(274, 356), (304, 356), (304, 266)], arrowhead=False))
# MX -> inbox -> IMAP -> otp -> agent
b.append(path([(560, 176), (594, 176), (594, 196), (628, 196)], color=GREEN))
b.append(path([(735, 232), (735, 258)], color=GREEN))
b.append(path([(840, 296), (908, 296)], color=GREEN))
b.append(path([(1025, 332), (1025, 368)], color=GREEN))
# Swap the host later by repointing MX
b.append(path([(560, 204), (580, 204), (580, 396), (628, 396)], color=INK, dashed=True))

write(
    OUT,
    svg(
        1200,
        500,
        "One address per site on your own domain",
        "Each website gets its own address on a domain you own. The domain's MX points to iCloud+, whose catch-all inbox receives mail for every address; the local agent's otp script reads it over IMAP with an app password, searching by recipient and time. Repointing MX to another mail host keeps every address.",
        b,
    ),
)
