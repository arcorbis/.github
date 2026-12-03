from pathlib import Path

NAVY, PAPER, WHITE = "#0B1426", "#F5F3EE", "#FFFFFF"
GOLD = '<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E9C77B"/><stop offset="1" stop-color="#B98A3C"/></linearGradient>'

# geometric lowercase wordmark: x-height 100, one stroke weight
def word(ink, x, y):
    glyphs = [("M80 0V100M80 50A40 50 0 1 0 80 50.1", 80), ("M0 100V0M0 44C0 14 20 0 48 2", 48),
              ("M74 18C64 6 54 0 42 0C18 0 0 22 0 50S18 100 42 100C54 100 64 94 74 82", 74),
              ("M44 0C68 0 88 22 88 50S68 100 44 100S0 78 0 50S20 0 44 0Z", 88), ("M0 100V0M0 44C0 14 20 0 48 2", 48),
              ("M0 -48V100M0 50A40 50 0 1 0 0 49.9", 80), ("M0 0V100M0 -34V-33", 0),
              ("M58 14C50 4 40 0 29 0C13 0 2 10 2 24C2 56 60 40 60 76C60 90 48 100 31 100C18 100 8 95 0 85", 60)]
    out, cursor = "", 0
    for d, width in glyphs:
        out += f'<path transform="translate({cursor} 0)" d="{d}"/>'
        cursor += width + 36
    return f'<g transform="translate({x} {y})" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round">{out}</g>', cursor - 36

def svg(w, h, defs, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>\n'


def mark(ink, gold="url(#g)", cut=12, mask="m"):
    defs = (f'<mask id="{mask}" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512"><circle cx="256" cy="256" r="176" fill="#fff"/>'
            f'<path d="M60 330C120 170 300 120 460 190C320 170 170 220 60 330Z" fill="#000" stroke="#000" stroke-width="{cut}" stroke-linejoin="round"/></mask>')
    body = (f'<g mask="url(#{mask})"><rect width="512" height="512" fill="{ink}"/>'
            f'<path d="M60 330C120 170 300 120 460 190V40H60Z" fill="{gold}"/></g>')
    return defs, body

def avatar(name, ink, back, cut=12, scale=.86):
    defs, body = mark(ink, cut=cut)
    Path(f"{name}.svg").write_text(svg(512, 512, GOLD + defs, f'<rect width="512" height="512" fill="{back}"/><g transform="translate(256 256) scale({scale}) translate(-256 -256)">{body}</g>'))

avatar("org-avatar", WHITE, NAVY)
avatar("org-avatar-light", NAVY, PAPER)
avatar("org-favicon", WHITE, NAVY, cut=24, scale=1.1)
for name, ink in (("org-lockup", NAVY), ("org-lockup-dark", WHITE)):
    defs, body = mark(ink)
    text, width = word(ink, 520, 206)
    Path(f"{name}.svg").write_text(svg(520 + width + 90, 512, GOLD + defs, body + text))
defs, body = mark("currentColor", gold="currentColor")
Path("org-mark-mono.svg").write_text(svg(512, 512, defs, body))
