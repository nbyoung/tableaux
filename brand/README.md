# Tableaux brand

The Tableaux marks and palette. `source/` holds the masters; `assets/` holds what `extract.py` cuts from them. Edit a master, never an asset.

## Tag line

**Boss your agents in Git.** Each repository's social preview carries its own line beneath its name:

| Repository | Line |
|---|---|
| tableaux | Boss your agents in Git |
| tablo | Tableaux plumbing |
| tabloio | Git in - Text out |
| tableaud | Web pages & daemon |
| tablotui | Terminal UI |

## Marks

Each logo is a T-bar and a dot on a 75 pt square, drawn on a 5 pt grid.

| Asset | Use |
|---|---|
| `assets/logo-3d.svg` | the README and the masthead of `tableaud serve`; a dark rule lightens the bars |
| `assets/logo-3d-dark.svg` | the README's dark `<picture>` source, since GitHub's theme does not reach an SVG's media rule |
| `assets/logo-flat.svg` | the masthead of a `tableaud export` and the favicon of `tableaud serve`; a dark rule lightens the bars |
| `assets/logo-flat-dark.svg` | the flat logo on a dark ground where the reader ignores the media rule, such as a video's SVG decoder |
| `assets/logo-outline.svg` | the favicon of a `tableaud export`, where the outline marks a static snapshot; black 3 pt lines on white, and a dark rule reverses them to white lines on black |
| `assets/social-NAME.png` | the GitHub social preview of each repository, 1280 × 640 |

The 3D logo's dot reproduces the five gradient layers of 🟢 in Windows 11's Segoe UI Emoji; its bars are Rule Ink lit from the upper right, as the dot is.

## Palette

`source/tableaux_colours.json` holds the palette. `hex` is the light theme's value; `dark_hex`, where present, is the dark theme's. `source/tableaux_graphics.svg` shows the light values as swatches.

| Colour | Light | Dark | Role |
|---|---|---|---|
| Rule Ink | `#1C1D1F` | `#E6E6E3` | the bars of the mark, structure and body text |
| Provenance Plum | `#663D80` | `#C8A6DD` | links, focus, provenance and highlights |
| Sheet Paper | `#F1F1EC` | `#212326` | bands, cell fill and the undefined state |
| Nominal Green | `#5FD295` | | the dot of the mark and the nominal state |
| At-risk Yellow | `#F8CA4D` | | the at_risk state and warning highlights |
| Stalled Red | `#CF253E` | `#EC6A7A` | the stalled state and error highlights |

The state colours follow the 🟢 🟡 🔴 emoji as Windows draws them, so a page's emoji and its palette agree. Green and yellow never carry text: neither reaches 4.5:1 on a light ground.

## Cutting the assets

```
pip install cairosvg              # for the social previews; the SVGs need nothing
python3 -I brand/extract.py       # from the repository root
```

The script reads the masters, writes every asset, and names each file it writes. Commit the masters and the assets together. `tableaud` embeds copies of `logo-3d.svg`, `logo-flat.svg` and `logo-outline.svg`, and its tests compare them with these.

GitHub sets a social preview only through each repository's settings: Settings → General → Social preview → Edit → Upload.
