---
name: polypings-design-system
description: Brand and UI design system for PolyPings and every sibling product (bots, websites, dashboards, Mini Apps, tools). Use whenever building or changing any user-facing page, component, Telegram bot message/profile, logo, favicon, social image or copy for PolyPings or a new product in the same family.
---

# PolyPings design system

PolyPings is a Telegram alert bot + website for Polymarket wallet tracking. Its look: **flat, dark-hero, Polymarket-adjacent blue,
green/red used only for YES/NO, chat previews that show the real product output.** This skill lets any agent rebuild that look
exactly, for PolyPings or for a new product in the same family.

## Files (read only what the task needs)

| Need | Read |
|---|---|
| Colours, fonts, radii, spacing (always) | `references/tokens.css` (CSS vars + Tailwind v4 `@theme`), `references/tokens.json` |
| A component (button, card, tabs, chat bubble, stepper, FAQ, nav, footer, form) | `references/components.md` |
| A whole page (landing, guide, tool, dashboard) | `references/layouts.md` + `templates/landing.html` or `templates/guide.html` |
| Telegram bot profile, commands, message formats | `references/telegram.md` |
| Writing any words | `references/voice.md` |
| Logo / favicon / avatar files and rules | `references/logo.md`, `assets/logo/`, `assets/favicon/` |
| A NEW product in the family | `references/new-product.md`, `assets/mark-template.svg` |
| Before calling anything done | `references/checklist.md` |

## Default stack

Astro (content sites) or plain HTML · **Tailwind CSS v4** with the `@theme` block from `tokens.css` · **Alpine.js** for small
interactions (tabs, stepper, accordion) · inline stroke SVG icons (Lucide style) · FastAPI backend · Telegram bot via aiogram.
If a project already uses another CSS framework (e.g. Bulma), keep the framework and map the same token values into it.
Never introduce a UI kit (shadcn, MUI, Bootstrap themes) on top: the components here are the kit.

## Workflow for every UI task

1. **Load tokens.** Copy `references/tokens.css` into the project (or confirm it is there). Use token names only, never raw hex.
2. **Pick the recipe.** Find the page type in `layouts.md`; start from the matching template instead of a blank file.
3. **Assemble from components.** Copy snippets from `components.md`; change words and data, keep classes and structure.
4. **Write the copy** with `voice.md`. Unknown facts become `[PLACEHOLDER]` — never invent numbers, users or quotes.
5. **Add brand assets:** logo variant matching the background, favicon set, `og:image`, using files in `assets/`.
6. **Run `checklist.md`** and fix every failing line. Report what you checked in your final message.

## The 10 rules that define the look

1. Section rhythm: dark `ink` hero → `surface` → white → `surface` → white → dark CTA block. Container 1200px, sections 96px tall padding.
2. One primary blue button per view (`brand`, white text, 12px radius). Secondary = outlined.
3. Green `yes` / red `no` mean YES/NO, buy/sell, success/error — nothing else. Always dark text on them.
4. Display type Inter Tight 700, tight tracking (-0.03 to -0.04em). Body Inter. Data (addresses, prices, hashes) JetBrains Mono.
5. Show the product's real output (Telegram chat bubbles, alert cards, charts) instead of illustrations or stock imagery.
6. Flat: no gradients-as-decoration, no glassmorphism, no glows. Shadows only on floating cards and chat windows.
7. Cards: white, 1px `line` border, 16px radius, 24px padding. Big panels 22px radius.
8. Interactions are explanatory: feature tabs switch a preview; tutorials are steppers with a preview; FAQ is an accordion.
9. Accessible by default: real buttons/links/labels, 4.5:1 text contrast, 44px targets, `motion-reduce` respected.
10. Every page footer: "Not affiliated with Polymarket." and "…information, not financial advice."

## New product? (summary — details in new-product.md)

Keep everything; change only: the **name**, the **glyph** inside the mark (same 160 grid, two flat halves, same arcs, ping dot, wave),
one **product accent** from the approved list (replaces `signal`), and the **hero visual** (that product's real output).

## Favicon `<head>` snippet

```html
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#1652F0">
<meta property="og:image" content="https://[DOMAIN]/polypings-og-image-1200x630.png">
<meta name="twitter:card" content="summary_large_image">
```

## Source of truth

Visual reference canvas (logo directions, lockups, avatar, colours, website, landing prototype):
https://claude.ai/artifact/LAn5foqUb6iPmZNaf3iHoz — if code and this skill disagree, this skill wins; update the canvas after.
