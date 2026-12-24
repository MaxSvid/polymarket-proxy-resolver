# Page recipes

Every page = sections stacked vertically. Each section: full-width background, inner container
`mx-auto max-w-[1200px] px-6`, vertical padding `py-24` (96px; `py-20` for short sections).
Alternate backgrounds so sections separate without borders: ink → surface → white → surface → white → ink CTA.
Mobile first: every two-column row is `flex flex-wrap` with `flex-[1_1_380px] min-w-0` children, so it stacks on phones with no breakpoints.

## 1. Landing page (product home) — template: `templates/landing.html`

| # | Section | Background | Content |
|---|---|---|---|
| 1 | Nav | ink | logo · 3 anchor links · primary button |
| 2 | Hero | ink | pill (newest feature) · H1 ≤ 8 words · lead 1–2 sentences · primary + secondary button · product visual |
| 3 | Features | surface | eyebrow + H2 · **feature tabs + chat preview** (3–5 tabs) |
| 4 | Tutorial | white | eyebrow + H2 "Your first X in 3 steps" · **stepper + preview** · 3 guide cards linking to /guides/* |
| 5 | Value points | surface | 3 icon points answering the top objections (trust, speed, price) |
| 6 | FAQ | white | 4–6 questions, accordion, max-width 800 |
| 7 | Closing CTA | white with ink block | H2 + one line + primary button |
| 8 | Footer | white | copyright + "not affiliated" + "not financial advice" |

Not included on purpose: logo walls / "used by N users" sections, testimonials. Add social proof only when it is real and verifiable.

## 2. Guide / tutorial page — template: `templates/guide.html`

One page per question people search (SEO). URL `/guides/<slug>`.
- Nav (same as landing).
- Header on `mist`: breadcrumb "Guides / <title>" · H1 = the search question in plain words · "x min read · updated <date>".
- Body: max-width 720px, 17–18px text, line-height 1.7, H2 per step, numbered steps, real screenshots
  (`rounded-card border border-line`), callout boxes for warnings (`bg-brand-soft` border-l none, rounded-card, p-5).
- End: "Try it now" box with primary button → bot.
- "Related guides": 3 guide cards.
- Footer.

## 3. Tool page (e.g. wallet tracer)

- Nav.
- Dark section: eyebrow + H2 + one line + the form (label, input, button in one row).
- Result area under the form: nodes as cards in a row with "→ controls →" connectors (see Website board on the canvas), stacking on mobile.
- States to design for every tool: empty (before search), loading (skeleton cards, no spinner-only), result, error (plain sentence + what to do), not found.

## 4. Dashboard / app screen (later: Mini App, positions, PnL)

- Light theme, `surface` background, white cards.
- Top bar: logo mark only (32px) · page title · user/Telegram avatar.
- Content: grid of cards `grid-cols-[repeat(auto-fit,minmax(320px,1fr))] gap-5`.
- Numbers in `font-mono`, positive in `#0A7D52` text (darker green, 5.2:1 on white), negative in `#C53030` (5.5:1);
  never use `yes`/`no` bright colours for small text.
- Tables: header row `text-[13px] uppercase tracking-[0.06em] text-subtle`, rows `border-b border-line-soft py-3`,
  wrap wide tables in `overflow-x-auto`.
- Telegram Mini App: respect Telegram's theme (read `Telegram.WebApp.themeParams`) but keep brand blue for buttons.

## Breakpoints & spacing

- Container 1200px, gutters 24px.
- Text sizes shrink once at `md` (768px): H1 44 → 68, H2 36 → 46. Everything else stays.
- Gaps: 8 / 12 / 16 / 24 / 32 / 40 / 56. Pick from this list only.
