"""Generate 54 original playing-card faces and a matching card back as SVGs."""

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent / "cards" / "svg"
OUT.mkdir(exist_ok=True)

SUITS = {
    "spades": ("♠", "#17212b"),
    "hearts": ("♥", "#c7354b"),
    "diamonds": ("♦", "#c7354b"),
    "clubs": ("♣", "#17212b"),
}
RANKS = [
    ("A", "ace"),
    ("2", "2"),
    ("3", "3"),
    ("4", "4"),
    ("5", "5"),
    ("6", "6"),
    ("7", "7"),
    ("8", "8"),
    ("9", "9"),
    ("10", "10"),
    ("J", "jack"),
    ("Q", "queen"),
    ("K", "king"),
]


def text(x, y, content, size, color, extra=""):
    return (
        f'<text x="{x}" y="{y}" text-anchor="middle" '
        f'font-family="Georgia, \'Times New Roman\', serif" font-size="{size}" '
        f'font-weight="700" fill="{color}" {extra}>{escape(content)}</text>'
    )


def pip(x, y, suit, color, size=39, rotate=False):
    rotation = f' transform="rotate(180 {x} {y})"' if rotate else ""
    return (
        f'<text x="{x}" y="{y + size * .34:.1f}" text-anchor="middle" '
        f'font-family="DejaVu Sans, Segoe UI Symbol, sans-serif" '
        f'font-size="{size}" fill="{color}"{rotation}>{suit}</text>'
    )


def corner(rank, suit, color, x, y, rotate=False):
    turn = ' transform="rotate(180 120 168)"' if rotate else ""
    return (
        f'<g{turn}>{text(x, y, rank, 34, color)}'
        f'{pip(x, y + 34, suit, color, 22)}</g>'
    )


def court_figure(rank, suit, color):
    """A small, original geometric court portrait, reflected for a two-way face."""
    # Shared ornamental frame and portrait details; vary the crown/cap by rank.
    headwear = {
        "J": (
            '<path d="M91 104 Q92 78 120 75 Q148 78 149 104 L140 99 '
            'L137 88 Q120 96 103 87 L100 100 Z" fill="#d9aa55" stroke="#473b32" stroke-width="2"/>'
            '<path d="M121 77 Q151 53 148 84 Q139 91 126 88" fill="#c7354b" stroke="#473b32" stroke-width="2"/>'
        ),
        "Q": (
            '<path d="M91 102 L96 78 L109 92 L120 70 L131 92 L145 78 L149 103 Z" '
            'fill="#d9aa55" stroke="#473b32" stroke-width="2"/>'
            '<circle cx="120" cy="78" r="4" fill="#c7354b"/>'
        ),
        "K": (
            '<path d="M91 103 L96 77 L109 91 L120 68 L131 91 L145 77 L149 103 Z" '
            'fill="#d9aa55" stroke="#473b32" stroke-width="2"/>'
            '<path d="M120 69 L120 91 M99 81 L106 96 M141 81 L134 96" '
            'stroke="#473b32" stroke-width="2"/>'
        ),
    }[rank]
    beard = (
        '<path d="M99 123 Q120 139 141 123 L137 146 L120 158 L103 146 Z" '
        'fill="#80533c" stroke="#473b32" stroke-width="2"/>'
        if rank == "K" else ""
    )
    hair = (
        '<path d="M94 112 Q87 91 104 88 L103 116 M146 112 Q153 91 136 88 L137 116" '
        'fill="#80533c" stroke="#473b32" stroke-width="2"/>'
        if rank != "J" else
        '<path d="M96 111 Q91 92 105 87 L106 107 M144 111 Q149 92 135 87 L134 107" '
        'fill="#80533c" stroke="#473b32" stroke-width="2"/>'
    )
    face = (
        f'<path d="M103 98 Q120 88 137 98 L135 122 Q131 137 120 140 '
        f'Q109 137 105 122 Z" fill="#f0c89f" stroke="#473b32" stroke-width="2"/>'
        '<path d="M109 112 h6 M125 112 h6 M116 125 q4 3 8 0" '
        'fill="none" stroke="#473b32" stroke-width="2" stroke-linecap="round"/>'
    )
    robe = (
        '<path d="M77 193 Q82 157 103 147 L120 158 L137 147 '
        'Q158 157 163 193 Z" fill="#263d56" stroke="#473b32" stroke-width="2"/>'
        '<path d="M103 148 L120 177 L137 148 M120 177 V193" '
        'fill="none" stroke="#d9aa55" stroke-width="4"/>'
    )
    weapon = (
        '<path d="M155 149 L163 184 M151 157 L160 155 M158 181 L166 179" '
        'fill="none" stroke="#d9aa55" stroke-width="3"/>'
        if rank == "J" else
        f'<text x="155" y="177" text-anchor="middle" font-size="25" fill="{color}">{suit}</text>'
    )
    one = (
        '<g>'
        '<path d="M69 70 Q120 51 171 70 L165 193 Q120 205 75 193 Z" '
        'fill="#fffdf6" stroke="#d5c7aa" stroke-width="1.5"/>'
        f'<path d="M78 77 Q120 63 162 77" fill="none" stroke="{color}" stroke-width="2"/>'
        f'{text(120, 91, rank, 16, color)}'
        f'{headwear}{hair}{face}{beard}{robe}{weapon}'
        f'<path d="M78 188 Q120 198 162 188" fill="none" stroke="{color}" stroke-width="2"/>'
        f'{pip(120, 190, suit, color, 15)}'
        '</g>'
    )
    return (
        f'<g transform="translate(120 168) scale(.88) translate(-120 -168)">'
        f'<rect x="51" y="51" width="138" height="234" rx="8" '
        f'fill="#f8f3e8" stroke="{color}" stroke-width="2"/>'
        f'{one}<g transform="rotate(180 120 168)">{one}</g>'
        f'<path d="M57 168 H183" stroke="{color}" stroke-width="1" opacity=".35"/>'
        f'</g>'
    )


def card_svg(rank, filename_rank, suit_name, suit, color):
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="240" height="336" viewBox="0 0 240 336">',
        '<title>' + escape(f"{filename_rank.title()} of {suit_name.title()}") + '</title>',
        '<rect x="1.5" y="1.5" width="237" height="333" rx="15" fill="#fffdf8" stroke="#c9c1b3" stroke-width="3"/>',
        corner(rank, suit, color, 25, 38),
        corner(rank, suit, color, 25, 38, True),
    ]
    if rank in ("J", "Q", "K"):
        parts.append(court_figure(rank, suit, color))
    elif rank == "A":
        parts.extend([
            f'<circle cx="120" cy="168" r="49" fill="none" stroke="{color}" stroke-width="2" opacity=".3"/>',
            pip(120, 177, suit, color, 76),
            f'<path d="M91 239 H149" stroke="{color}" stroke-width="2" opacity=".45"/>',
        ])
    else:
        positions = {
            "2": [(120, 89), (120, 247)],
            "3": [(120, 89), (120, 168), (120, 247)],
            "4": [(83, 99), (157, 99), (83, 237), (157, 237)],
            "5": [(83, 99), (157, 99), (120, 168), (83, 237), (157, 237)],
            "6": [(83, 89), (157, 89), (83, 168), (157, 168), (83, 247), (157, 247)],
            "7": [(83, 89), (157, 89), (83, 142), (157, 142), (120, 168), (83, 247), (157, 247)],
            "8": [(83, 89), (157, 89), (83, 142), (157, 142), (83, 194), (157, 194), (83, 247), (157, 247)],
            "9": [(80, 91), (120, 91), (160, 91), (80, 168), (120, 168), (160, 168), (80, 245), (120, 245), (160, 245)],
            "10": [(80, 87), (160, 87), (80, 130), (120, 130), (160, 130), (80, 206), (120, 206), (160, 206), (80, 249), (160, 249)],
        }[rank]
        for x, y in positions:
            # Lower pips face the opposite direction, as on a physical card.
            parts.append(pip(x, y, suit, color, 28, rotate=y > 168))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def joker_svg(color, accent, name):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="240" height="336" viewBox="0 0 240 336">
<title>{name} Joker</title>
<rect x="1.5" y="1.5" width="237" height="333" rx="15" fill="#fffdf8" stroke="#c9c1b3" stroke-width="3"/>
<g fill="{color}" font-family="Georgia, 'Times New Roman', serif" font-weight="700">
  <text x="29" y="35" text-anchor="middle" font-size="13" letter-spacing=".2">JOKER</text>
  <path d="M29 41 L32 48 L39 51 L32 54 L29 61 L26 54 L19 51 L26 48 Z" fill="{accent}"/>
</g>
<g transform="rotate(180 120 168)" fill="{color}" font-family="Georgia, 'Times New Roman', serif" font-weight="700">
  <text x="29" y="35" text-anchor="middle" font-size="13" letter-spacing=".2">JOKER</text>
  <path d="M29 41 L32 48 L39 51 L32 54 L29 61 L26 54 L19 51 L26 48 Z" fill="{accent}"/>
</g>
<g transform="translate(120 168) scale(.9) translate(-120 -168)">
<rect x="43" y="47" width="154" height="242" rx="12" fill="#f8f3e8" stroke="{color}" stroke-width="2"/>
<path d="M56 82 Q120 62 184 82 M56 254 Q120 274 184 254" fill="none" stroke="{accent}" stroke-width="3"/>
<g stroke="#473b32" stroke-width="2" stroke-linejoin="round">
  <path d="M80 155 Q65 119 87 112 Q97 110 101 127 Q104 100 120 101 Q136 100 139 127 Q145 109 156 114 Q177 122 159 156 Z" fill="{color}"/>
  <circle cx="83" cy="113" r="7" fill="{accent}"/><circle cx="120" cy="101" r="7" fill="{accent}"/><circle cx="158" cy="115" r="7" fill="{accent}"/>
  <path d="M90 148 Q120 132 150 148 L145 181 Q139 201 120 204 Q101 201 95 181 Z" fill="#f0c89f"/>
  <path d="M104 169 h8 M128 169 h8 M113 184 Q120 190 127 184" fill="none" stroke-linecap="round"/>
  <path d="M74 247 Q77 208 99 198 L120 212 L141 198 Q163 208 166 247 Z" fill="{color}"/>
  <path d="M99 199 L120 225 L141 199 M120 225 V246" fill="none" stroke="{accent}" stroke-width="4"/>
  <path d="M91 216 l-9 13 15 1 M149 216 l9 13-15 1" fill="none" stroke="{accent}" stroke-width="3"/>
</g>
<path d="M120 279 l-7 7 7 7 7-7 Z" fill="{accent}"/>
</g>
</svg>
"""


def card_back_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" width="240" height="336" viewBox="0 0 240 336">
<title>Playing Card Back</title>
<defs>
  <pattern id="woven-diamonds" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M12 0 L24 12 L12 24 L0 12 Z M0 0 L24 24 M24 0 L0 24"
          fill="none" stroke="#d9aa55" stroke-width=".8"/>
    <path d="M12 5 L19 12 L12 19 L5 12 Z"
          fill="none" stroke="#c7354b" stroke-width=".7"/>
  </pattern>
  <clipPath id="card-back-clip">
    <rect x="10" y="10" width="220" height="316" rx="14"/>
  </clipPath>
</defs>
<rect x="1.5" y="1.5" width="237" height="333" rx="15" fill="#fffdf8" stroke="#c9c1b3" stroke-width="3"/>
<g clip-path="url(#card-back-clip)">
  <rect x="10" y="10" width="220" height="316" rx="14" fill="#263d56"/>
  <rect x="10" y="10" width="220" height="316" fill="url(#woven-diamonds)"/>
  <rect x="18" y="18" width="204" height="300" rx="10" fill="none" stroke="#d9aa55" stroke-width="2.5"/>
  <rect x="24" y="24" width="192" height="288" rx="7" fill="none" stroke="#c7354b" stroke-width="1.5"/>
  <path d="M36 40 L200 296 M200 40 L36 296 M36 296 L200 40 M200 296 L36 40"
        fill="none" stroke="#d9aa55" stroke-width="1" opacity=".85"/>
  <path d="M120 68 L191 168 L120 268 L49 168 Z"
        fill="#263d56" stroke="#d9aa55" stroke-width="3"/>
  <path d="M120 82 L177 168 L120 254 L63 168 Z"
        fill="none" stroke="#c7354b" stroke-width="2"/>
  <path d="M120 98 L163 168 L120 238 L77 168 Z"
        fill="none" stroke="#d9aa55" stroke-width="1.5"/>
  <path d="M120 108 L132 151 L168 168 L132 185 L120 228 L108 185 L72 168 L108 151 Z"
        fill="#c7354b" stroke="#d9aa55" stroke-width="2"/>
  <path d="M120 126 L127 160 L154 168 L127 176 L120 210 L113 176 L86 168 L113 160 Z"
        fill="#d9aa55" stroke="#263d56" stroke-width="2"/>
  <path d="M120 158 L130 168 L120 178 L110 168 Z"
        fill="#d9aa55" stroke="#263d56" stroke-width="2"/>
</g>
</svg>
"""


for suit_name, (symbol, color) in SUITS.items():
    for rank, filename_rank in RANKS:
        (OUT / f"{filename_rank}_of_{suit_name}.svg").write_text(
            card_svg(rank, filename_rank, suit_name, symbol, color),
            encoding="utf-8",
        )

for name, color, accent in (
    ("red_joker", "#a6243c", "#d9aa55"),
    ("black_joker", "#263d56", "#c7354b"),
):
    (OUT / f"{name}.svg").write_text(
        joker_svg(color, accent, name.split("_")[0].title()),
        encoding="utf-8",
    )

(OUT / "card_back.svg").write_text(card_back_svg(), encoding="utf-8")

print(f"Generated {len(list(OUT.glob('*.svg')))} SVG files in {OUT}")
