"""Generate the profile's badge SVGs locally so the README never depends on a badge service."""
import re
import sys
from pathlib import Path

from PIL import ImageFont

ICONS = Path(sys.argv[1])  # folder of simple-icons SVGs
OUT = Path(__file__).resolve().parent.parent / "assets" / "badges"
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 11)
FONT_BOLD = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 10)


def icon_path(name):
    if not name:
        return None
    svg = (ICONS / f"{name}.svg").read_text()
    return re.search(r'<path d="([^"]+)"', svg).group(1)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def chip(slug, text, bg, icon=None, fg="#fff"):
    """Single-segment flat chip: [icon] Text"""
    tw = FONT.getlength(text)
    pad, isz = 8, 14
    ix = pad
    tx = pad + (isz + 5 if icon else 0)
    w = int(tx + tw + pad)
    p = icon_path(icon)
    icon_svg = (f'<svg x="{ix}" y="4" width="{isz}" height="{isz}" viewBox="0 0 24 24">'
                f'<path fill="{fg}" d="{p}"/></svg>') if p else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="22" role="img" aria-label="{esc(text)}">'
           f'<title>{esc(text)}</title><rect width="{w}" height="22" rx="5" fill="{bg}"/>{icon_svg}'
           f'<text x="{tx}" y="15" fill="{fg}" font-family="DejaVu Sans,Verdana,Geneva,sans-serif" font-size="11">{esc(text)}</text></svg>')
    (OUT / f"{slug}.svg").write_text(svg)


def button(slug, label, value, bg, icon=None):
    """Larger two-part link button: [icon] LABEL | value"""
    lw = FONT_BOLD.getlength(label.upper()) + 1.2 * len(label)
    vw = FONT.getlength(value)
    pad, isz, h = 12, 16, 32
    lx = pad + (isz + 7 if icon else 0)
    split = int(lx + lw + pad)
    w = int(split + pad + vw + pad)
    p = icon_path(icon)
    icon_svg = (f'<svg x="{pad}" y="8" width="{isz}" height="{isz}" viewBox="0 0 24 24">'
                f'<path fill="#fff" d="{p}"/></svg>') if p else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" role="img" aria-label="{esc(label)}: {esc(value)}">'
           f'<title>{esc(label)}: {esc(value)}</title>'
           f'<clipPath id="r"><rect width="{w}" height="{h}" rx="6"/></clipPath><g clip-path="url(#r)">'
           f'<rect width="{split}" height="{h}" fill="{bg}"/><rect x="{split}" width="{w - split}" height="{h}" fill="#24292f"/></g>'
           f'{icon_svg}<text x="{lx}" y="20" fill="#fff" font-family="DejaVu Sans,Verdana,sans-serif" font-size="10" '
           f'font-weight="bold" letter-spacing="1.2">{esc(label.upper())}</text>'
           f'<text x="{split + pad}" y="20.5" fill="#fff" font-family="DejaVu Sans,Verdana,sans-serif" font-size="11">{esc(value)}</text></svg>')
    (OUT / f"{slug}.svg").write_text(svg)


OUT.mkdir(parents=True, exist_ok=True)
button("portfolio", "Portfolio", "portfolio.mwien.com", "#0f766e")
button("linkedin", "LinkedIn", "Mueen Aly", "#0A66C2", "linkedin")
button("email", "Email", "hello@mwien.com", "#C2410C", "gmail")

CHIPS = [
    ("flutter", "Flutter", "#02569B", "flutter"), ("dart", "Dart", "#0175C2", "dart"),
    ("swift", "Swift", "#F05138", "swift"), ("swiftui", "SwiftUI", "#1572B6", "swift"),
    ("kotlin", "Kotlin", "#7F52FF", "kotlin"), ("react-native", "React Native", "#2b3a4a", "react"),
    ("riverpod", "Riverpod", "#0E5CA8", None), ("bloc", "BLoC", "#0B4F8A", None),
    ("provider", "Provider", "#2F6FB3", None), ("getx", "GetX", "#7B3FC4", None),
    ("arkit", "ARKit", "#3a3f47", "apple"), ("lidar", "LiDAR", "#3a3f47", "apple"),
    ("metal", "Metal", "#4a4f57", "apple"), ("mediapipe", "MediaPipe", "#00838F", "google"),
    ("mlkit", "ML Kit", "#3367D6", "google"),
    ("firebase", "Firebase", "#DD2C00", "firebase"), ("nodejs", "Node.js", "#3C873A", "nodedotjs"),
    ("fastapi", "FastAPI", "#009688", "fastapi"), ("postgresql", "PostgreSQL", "#336791", "postgresql"),
    ("graphql", "GraphQL", "#C2177E", "graphql"), ("aws", "AWS", "#232F3E", "amazonwebservices"),
    ("nextjs", "Next.js", "#3a3f47", "nextdotjs"), ("react", "React", "#2b3a4a", "react"),
    ("typescript", "TypeScript", "#3178C6", "typescript"),
    ("app-store", "App Store", "#0D84E8", "appstore"), ("google-play", "Google Play", "#3C3C3C", "googleplay"),
    ("github-actions", "GitHub Actions", "#2088FF", "githubactions"), ("fastlane", "Fastlane", "#0B8A3E", "fastlane"),
    ("stripe", "Stripe", "#635BFF", "stripe"),
]
for c in CHIPS:
    chip(*c)
print(f"wrote {len(CHIPS) + 3} badges to {OUT}")
