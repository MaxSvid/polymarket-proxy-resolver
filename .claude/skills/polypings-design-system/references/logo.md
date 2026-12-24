# Logo

Files: `assets/logo/` (SVG, wordmark already converted to outlines — no font needed).

| File pattern | Use |
|---|---|
| `polypings-logo-horizontal-{color,dark-bg,white,black}.svg` | Default. Headers, docs, slides |
| `polypings-logo-stacked-*.svg` | Square spaces: footer, splash, about |
| `polypings-mark-*.svg` | Symbol only, ≥ 64 px |
| `polypings-wordmark-*.svg` | Text only, when the mark is already nearby |
| `polypings-app-icon-{rounded,square,circle}.svg` | App/bot avatar, social profile |
| `polypings-app-icon-small-*.svg` | 16–48 px (no arcs, bigger tail) |
| `assets/favicon/*` | Drop into the website root; see `<head>` snippet in SKILL.md |

Variant by background: white/light → `color` · ink/dark → `dark-bg` · brand blue or photo → `white` · print/fax/1-colour → `black`.

## Construction (so new marks match — see new-product.md)

- 160 × 160 grid. Symbol centred at x = 80.
- **Glyph:** a simple object (whale tail) split down the middle into two flat halves:
  left half `brand` (#1652F0), right half `signal` (#4C8DFF). On dark: `signal` / `signal-light`.
  No outlines, no gradients, no facets.
- **Signal arcs:** two pairs of arcs either side, centred (80, 90): inner r = 60 in `yes` green, outer r = 74 in light blue `#A9C3FF`,
  each spanning ±30°, stroke 7, round caps.
- **Ping dot:** circle r = 7 at (80, 46), `yes` green. Also the dot on the "i" of the wordmark.
- **Ground line:** small 3-bump wave under the glyph, stroke 5, `signal`.
- **Wordmark:** Inter Tight 700, tracking -0.035em; "poly" ink, "pings" brand.
- **Lockup:** mark height = 1.78 × wordmark font size; gap = 0.28 × font size; wordmark centred vertically.

## Rules

- Clear space on every side = 2 × the ping dot's diameter.
- Minimum: mark 24 px (use small app icon below 48 px), horizontal logo 120 px wide.
- Don't: stretch, rotate, recolour outside the variants, add shadows/glows/gradients, put the colour logo on brand blue, put text closer than clear space.
