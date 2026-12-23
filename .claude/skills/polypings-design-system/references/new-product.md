# Making a new product in this family

Use this when building ANY new product (bot, dashboard, tool, site) so it feels like a sibling of PolyPings.

## What stays identical (the family)

- All neutrals, type (Inter Tight / Inter / JetBrains Mono), radii, shadows, spacing, components, page recipes.
- `yes` / `no` meaning colours and their rule (meaning only).
- `brand` blue for primary buttons and links. Products share one button colour so they feel like one company.
- Voice rules and the footer lines (adapt the "not affiliated" line to the venue the product reads from).

## What changes per product (only these 4 things)

1. **Name.** Pattern: short venue/domain hint + what it does, two syllables + one word, lower-case wordmark.
   Examples: polypings (Polymarket + pings), hyperpings (Hyperliquid alerts), polyarb (arbitrage), kairos (platform).
   Never the full venue brand ("Polymarket", "Kalshi") inside the name.
2. **Glyph.** Replace the whale tail with ONE simple object that says what the product does, built on the same grid
   (see `assets/mark-template.svg`): two flat halves `brand` + product accent, same arcs, same ping dot, same wave/ground.
   Ideas: arbitrage → two arrows crossing; analytics → three bars; tracer → a node linked to a node; HFT → a lightning bolt.
3. **Product accent** (replaces `signal` as the second tone of the glyph and the wordmark's second word on dark).
   Pick ONE from the approved list (all measured ≥ 3:1 as large graphics on white AND on ink, so one value works on both):

   | Accent | Hex | Good for |
   |---|---|---|
   | Signal Blue (default) | `#4C8DFF` | alerts, tracking (PolyPings) |
   | Violet | `#7C5CFF` | analytics, research, AI agents |
   | Cyan | `#0891B2` | data, pipelines, infrastructure |
   | Amber | `#D97706` | trading, arbitrage, speed (dark text on it) |

   Never pick a green or red accent: those belong to `yes`/`no`.
4. **Hero visual.** Always the product's real output (an alert, a chart, a trace), never stock art.

## Steps (do them in order)

1. Name → check Telegram username, domain and GitHub repo availability before designing.
2. Copy `assets/mark-template.svg`, draw the new glyph as two halves inside the guide box, delete the guides layer.
3. Export variants (color / dark-bg / white / black) by swapping the colour values listed in logo.md.
4. Wordmark: same font settings; second word in `brand` (on dark: the accent).
5. Create `tokens.css` for the product: copy PolyPings tokens, change only `--pp-signal` (and `--color-signal`) to the accent.
6. Build pages from `templates/` + `layouts.md`. Change words, keep structure.
7. Bot (if any): follow telegram.md with the new name.
8. Run `checklist.md` before shipping.
