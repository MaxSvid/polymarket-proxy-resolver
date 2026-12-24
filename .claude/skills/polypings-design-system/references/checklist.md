# Ship checklist

Run through every line before a page, bot change or asset is called done. Report anything that fails.

## Brand
- [ ] Only token colours used (search the diff for `#` hex values not in tokens.css).
- [ ] Green/red used only for YES/NO, buy/sell, success/error.
- [ ] Correct logo variant for the background; clear space respected; no stretched logo.
- [ ] Fonts: display = Inter Tight, body = Inter, data = JetBrains Mono. Nothing else.
- [ ] Footer has "Not affiliated with …" and "not financial advice".

## Copy
- [ ] No invented numbers, users, testimonials or logos. Unknowns are `[PLACEHOLDER]`.
- [ ] No profit promises or advice. Headlines ≤ 8 words. Buttons = verb + object.

## Accessibility
- [ ] Text contrast ≥ 4.5:1 (≥ 3:1 for 24px+ text). `subtle` (#6B7280) only on white/mist, never on surface tints darker than #F5F7FB.
- [ ] Every input has a `<label>`; icon-only buttons have `aria-label`; decorative SVGs `aria-hidden="true"`.
- [ ] Real `<a>` / `<button>` elements, reachable by Tab, visible focus ring.
- [ ] Touch targets ≥ 44px.
- [ ] Animations stop under `prefers-reduced-motion` (use `motion-reduce:` in Tailwind).

## Layout
- [ ] Works at 375px wide: rows stack, nothing scrolls sideways except data tables inside `overflow-x-auto`.
- [ ] Container 1200px, section padding 96px (80px short sections), gaps from the spacing list.

## SEO / sharing (websites)
- [ ] One `<h1>`; `<title>` ≤ 60 chars; meta description ≤ 155 chars.
- [ ] Favicon set + `og:image` (1200×630) + `twitter:card` in `<head>`.
- [ ] Guides are separate pages with their own URL; sitemap generated.

## Telegram (bots)
- [ ] Profile texts within limits; commands set; avatar is the square app icon.
- [ ] Alerts use the exact alert format; settings edit messages instead of sending new ones.
