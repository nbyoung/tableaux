#!/usr/bin/env python3
"""Cut the Tableaux marks out of the master drawing.

Usage: python3 -I brand/extract.py   (from the repository root)

Reads source/tableaux_graphics.svg (the Inkscape master) and
source/tableaux_colours.json (the palette), and writes to assets/:

  logo-3d.svg           the 3D logo; a dark rule lightens the bars
  logo-3d-dark.svg      the 3D logo with the dark bars fixed, for <picture>
  logo-flat.svg         the flat logo; a dark rule lightens the bars
  logo-flat-dark.svg    the flat logo with the dark ink fixed, for a reader that ignores the rule
  logo-outline.svg      the outline logo, black on white; a dark rule reverses it
  social-NAME.png       the GitHub social preview of each repository, 1280 x 640

Each logo keeps the master's geometry on its own 75 pt square and drops the
Inkscape metadata. The PNGs need CairoSVG (pip install cairosvg); without it
the script writes the SVGs and says which PNGs it skipped. Re-run it after
editing the master; check the element ids below still match.
"""
import json, sys, html, xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC, OUT = HERE / "source", HERE / "assets"
NS = {"svg": "http://www.w3.org/2000/svg"}
ET.register_namespace("", NS["svg"])

# each logo's square, before its group's translate
VIEWBOX = "35.27795 148.16667 26.458333 26.458333"

# The repositories and the tag line under each name on its social preview.
CARDS = {
    "tableaux": ("Tableaux", "Boss your agents in Git"),
    "tablo": ("tablo", "Tableaux plumbing"),
    "tabloio": ("tabloio", "Git in - Text out"),
    "tablotui": ("tablotui", "Terminal UI"),
    "tableaud": ("tableaud", "Web pages & daemon"),
}

# The 3D bars in the dark theme: Rule Ink's dark value at the light, the
# interface's dark grey at the rim. The bevels stay as they are.
BARS_DARK = ("#E6E6E3", "#9A9DA3")


def palette():
    cs = json.loads((SRC / "tableaux_colours.json").read_text())["color_palette"]
    return {c["name"]: c for c in cs}


def master():
    return ET.parse(SRC / "tableaux_graphics.svg").getroot()


def by_id(root, i):
    el = root.find(f".//*[@id='{i}']")
    if el is None:
        sys.exit(f"extract.py: no element {i!r} in the master")
    return el


def style(el):
    return dict(kv.split(":", 1) for kv in (el.get("style") or "").split(";") if ":" in kv)


def clean(el):
    """An element as text, with no Inkscape attribute and no id."""
    el = ET.fromstring(ET.tostring(el))
    for e in el.iter():
        for k in [k for k in e.attrib if k.startswith("{") or k == "id"]:
            del e.attrib[k]
    return ET.tostring(el, encoding="unicode").replace(' xmlns="http://www.w3.org/2000/svg"', "")


def document(body, title, defs="", css=""):
    head = f'<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="{VIEWBOX}">\n<title>{title}</title>\n'
    if css:
        head += f"<style>{css}</style>\n"
    if defs:
        head += f"<defs>\n{defs}\n</defs>\n"
    return head + body + "\n</svg>\n"


def gradient(root, i):
    g = ET.fromstring(ET.tostring(by_id(root, i)))
    for k in [k for k in g.attrib if k.startswith("{")]:
        del g.attrib[k]
    return ET.tostring(g, encoding="unicode").replace(' xmlns="http://www.w3.org/2000/svg"', "")


def logo_3d(root, dark):
    """The 3D logo: the bars, the three bevels and the five layers of the dot."""
    ids = ["dot-base", "dot-top", "dot-highlight", "dot-rim", "dot-shade", "bars-base", "bevel-crossbar", "bevel-stem"]
    defs = "\n".join(gradient(root, i) for i in ids)
    stops = by_id(root, "bars-base").findall("svg:stop", NS)
    light = [style(s)["stop-color"] for s in stops]
    # The bars' stops take their colour from a class, so that a rule can change it.
    for n, s in enumerate(stops):
        old = ET.tostring(s, encoding="unicode").replace(' xmlns="http://www.w3.org/2000/svg"', "").strip()
        old_open = old.split("/>")[0]
        defs = defs.replace(old_open, f'<stop offset="{s.get("offset")}" class="bars{n}" ', 1)
    if dark:
        css = "".join(f".bars{n}{{stop-color:{c}}}" for n, c in enumerate(BARS_DARK))
    else:
        css = "".join(f".bars{n}{{stop-color:{c}}}" for n, c in enumerate(light))
        css += "@media (prefers-color-scheme: dark){" + "".join(
            f".bars{n}{{stop-color:{c}}}" for n, c in enumerate(BARS_DARK)) + "}"
    body = "\n".join(clean(by_id(root, i)) for i in [
        "bars-3d", "bevel-stem-upper", "bevel-stem-lower", "bevel-crossbar",
        "dot-3d-base", "dot-3d-top", "dot-3d-highlight", "dot-3d-rim", "dot-3d-shade"])
    return document(body, "Tableaux", defs, css)


def logo_flat(root, pal, dark):
    bars, dot = by_id(root, "bars-flat"), by_id(root, "dot-flat")
    ink = pal["Rule Ink"]
    if dark:
        css = f".ink{{fill:{ink['dark_hex']}}}"
    else:
        css = f".ink{{fill:{ink['hex']}}}@media (prefers-color-scheme: dark){{.ink{{fill:{ink['dark_hex']}}}}}"
    body = (f'<path class="ink" d="{bars.get("d")}"/>\n'
            f'<circle fill="{style(dot)["fill"]}" cx="{dot.get("cx")}" cy="{dot.get("cy")}" r="{dot.get("r")}"/>')
    return document(body, "Tableaux", css=css)


def outline(root):
    """The outline logo: the master's 3 pt lines, black on white. In the dark
    theme the colours change roles: white lines on black, at the same weight."""
    bars, dot = by_id(root, "bars-outline"), by_id(root, "dot-outline")
    css = (".line{fill:#FFFFFF;stroke:#000000}"
           "@media (prefers-color-scheme: dark){.line{fill:#000000;stroke:#FFFFFF}}")
    w = style(bars)["stroke-width"]
    body = (f'<path class="line" stroke-width="{w}" stroke-linejoin="miter" d="{bars.get("d")}"/>\n'
            f'<circle class="line" stroke-width="{style(dot)["stroke-width"]}" cx="{dot.get("cx")}" cy="{dot.get("cy")}" r="{dot.get("r")}"/>')
    return document(body, "Tableaux", css=css)


def card(logo, name, line, pal):
    """A social preview: the logo above the name and its line, centred on Sheet Paper."""
    inner = logo.split("\n", 1)[1].rsplit("</svg>", 1)[0]
    inner = inner.replace("<title>Tableaux</title>\n", "")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="640" viewBox="0 0 1280 640">\n'
            f'<rect width="1280" height="640" fill="{pal["Sheet Paper"]["hex"]}"/>\n'
            f'<svg x="520" y="97" width="240" height="240" viewBox="{VIEWBOX}">\n{inner}</svg>\n'
            f'<text x="640" y="465" text-anchor="middle" font-family="Liberation Sans, Arial, Helvetica, sans-serif" '
            f'font-weight="700" font-size="104" fill="{pal["Rule Ink"]["hex"]}">{html.escape(name)}</text>\n'
            f'<text x="640" y="535" text-anchor="middle" font-family="Liberation Sans, Arial, Helvetica, sans-serif" '
            f'font-size="44" fill="#5D6066">{html.escape(line)}</text>\n</svg>\n')


def main():
    root, pal = master(), palette()
    OUT.mkdir(exist_ok=True)
    files = {
        "logo-3d.svg": logo_3d(root, dark=False),
        "logo-3d-dark.svg": logo_3d(root, dark=True),
        "logo-flat.svg": logo_flat(root, pal, dark=False),
        "logo-flat-dark.svg": logo_flat(root, pal, dark=True),
        "logo-outline.svg": outline(root),
    }
    for name, text in files.items():
        (OUT / name).write_text(text)
        print("wrote", OUT / name)
    try:
        import cairosvg
    except ImportError:
        print("skipped the social previews: CairoSVG is absent")
        return
    # The card shows the light 3D logo: a social preview has no dark theme, and
    # CairoSVG ignores the media rule.
    for repo, (name, line) in CARDS.items():
        png = OUT / f"social-{repo}.png"
        cairosvg.svg2png(bytestring=card(files["logo-3d.svg"], name, line, pal).encode(), write_to=str(png))
        print("wrote", png)


if __name__ == "__main__":
    main()
