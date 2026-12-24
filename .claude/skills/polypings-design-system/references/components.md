# Components

Every snippet uses Tailwind v4 classes that come from `tokens.css` (`bg-brand`, `text-ink`, `rounded-card`, ...).
Interactive pieces use Alpine.js (`x-data`, `@click`). Copy them as they are, then change the words.
If a project uses plain CSS or Bulma instead, keep the same values from the tokens: the look matters, not the framework.

Contents: Buttons · Eyebrow + section heading · Pill / tag · Card · Feature card · Nav bar · Dark hero ·
Feature tabs + chat preview · Chat bubbles · Alert card · Tutorial stepper · Guide card · Value points · FAQ ·
Closing CTA · Footer · Form field · Mono data line · Logo lockup in HTML

---

## Buttons

Primary (one per view, the main action):
```html
<a href="#" class="inline-flex items-center justify-center rounded-btn bg-brand px-6 py-4 text-base font-semibold text-white hover:bg-brand-hover focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-brand">Add to Telegram</a>
```
Secondary on light:
```html
<a href="#" class="inline-flex items-center justify-center rounded-btn border border-[#C9D7FA] bg-white px-6 py-[15px] text-base font-semibold text-brand hover:border-brand">Trace a wallet</a>
```
Secondary on dark:
```html
<a href="#" class="inline-flex items-center justify-center rounded-btn border border-[#3A4766] px-6 py-[15px] text-base font-semibold text-white hover:border-on-dark">See features</a>
```
Rules: min height 44px (touch target). Label = verb + object ("Add to Telegram", "Trace wallet"), never "Click here" or "Submit".
Use `<a>` when it goes somewhere, `<button type="button">` when it does something on the page.

## Eyebrow + section heading

```html
<div class="flex max-w-[640px] flex-col gap-3">
  <span class="text-sm font-semibold uppercase tracking-[0.08em] text-brand">Features</span>
  <h2 class="font-display text-[40px] font-bold leading-[1.08] tracking-[-0.03em] text-ink md:text-[46px]">Everything happens in one chat</h2>
  <p class="text-lg leading-[1.55] text-muted">One sentence that says what the section shows.</p>
</div>
```

## Pill / tag

Status / "New" pill on dark:
```html
<a href="#" class="inline-flex items-center gap-2.5 rounded-full border border-line-dark bg-ink-2 py-1.5 pl-1.5 pr-3.5 text-sm text-on-dark">
  <span class="rounded-full bg-yes px-2 py-0.5 text-xs font-bold text-ink">New</span>Wallet tracer: proxy vs signer
</a>
```
Trade tags (meaning colours, dark text always):
```html
<span class="rounded-tag bg-yes px-2 py-0.5 text-xs font-bold text-ink">BUY YES</span>
<span class="rounded-tag bg-no px-2 py-0.5 text-xs font-bold text-ink">SELL NO</span>
<span class="rounded-tag bg-signal-light px-2 py-0.5 text-xs font-bold text-ink">Proxy · smart contract</span>
```

## Card

```html
<div class="flex flex-col gap-2.5 rounded-card border border-line bg-white p-6">
  <h3 class="text-xl font-semibold text-ink">Title</h3>
  <p class="text-base leading-[1.55] text-muted">Short description.</p>
</div>
```
On dark: `rounded-card border border-line-dark bg-ink-2 p-5 text-white`.

## Feature card with icon

Icons are inline stroke SVG (Lucide style: 24 viewBox, stroke 2, round caps), colour `brand`. Never emoji in the website UI.
```html
<div class="flex flex-col gap-2.5">
  <svg class="size-7" viewBox="0 0 24 24" fill="none" stroke="#1652F0" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>
  <h3 class="text-xl font-semibold text-ink">On-chain speed</h3>
  <p class="text-base leading-[1.55] text-muted">Alerts come from fills on Polygon, not a slow refresh.</p>
</div>
```

## Nav bar (dark)

```html
<header class="border-b border-[#1C2640] bg-ink">
  <div class="mx-auto flex max-w-[1200px] flex-wrap items-center justify-between gap-4 px-6 py-4">
    <a href="/" class="flex items-center gap-2.5" aria-label="PolyPings home">
      <img src="/logo/polypings-mark-dark-bg.svg" alt="" class="size-[42px]">
      <span class="font-display text-[25px] font-bold tracking-[-0.035em] text-white">poly<span class="text-link-dark">pings</span></span>
    </a>
    <nav aria-label="Main" class="flex flex-wrap items-center gap-x-7 gap-y-2">
      <a href="#features" class="text-[15px] font-medium text-on-dark hover:text-white">Features</a>
      <a href="#tutorials" class="text-[15px] font-medium text-on-dark hover:text-white">Tutorials</a>
      <a href="#faq" class="text-[15px] font-medium text-on-dark hover:text-white">FAQ</a>
      <a href="#" class="rounded-[10px] bg-brand px-[18px] py-3 text-[15px] font-semibold text-white hover:bg-brand-hover">Add to Telegram</a>
    </nav>
  </div>
</header>
```
Tip: for a pixel-exact wordmark use the SVG `assets/logo/polypings-logo-horizontal-dark-bg.svg` instead of text.

## Dark hero (MEE6 pattern: text left, visual right)

```html
<section class="overflow-hidden bg-ink text-white">
  <div class="mx-auto flex max-w-[1200px] flex-wrap items-center gap-14 px-6 pb-[104px] pt-24">
    <div class="flex min-w-0 flex-[1_1_480px] flex-col gap-[26px]">
      <!-- optional "New" pill here -->
      <h1 class="font-display text-[44px] font-bold leading-[1.02] tracking-[-0.04em] md:text-[68px]">The whale alert bot for Polymarket</h1>
      <p class="max-w-[520px] text-[19px] leading-[1.55] text-on-dark-muted">One or two sentences: what it does + the biggest objection removed.</p>
      <div class="flex flex-wrap gap-3"><!-- primary + secondary-on-dark buttons --></div>
    </div>
    <div class="relative h-[440px] min-w-0 flex-[1_1_420px]">
      <!-- product visual: the mark large + 2 floating alert cards (see Alert card) -->
    </div>
  </div>
</section>
```
Hero rules: one H1 per page, max ~8 words. Visual shows the PRODUCT OUTPUT (alerts, a chart), not stock art.

## Feature tabs + chat preview (the signature interaction)

Left: list of features as tabs. Right: a Telegram-style chat that shows exactly what that feature sends.
```html
<div x-data="{ tab: 0 }" class="flex flex-wrap items-start gap-8">
  <div role="tablist" aria-label="Features" class="flex min-w-0 flex-[1_1_380px] flex-col gap-2.5">
    <template x-for="(f, i) in [
      {t:'Trade alerts', d:'Every buy and sell from wallets you follow, the moment it fills.'},
      {t:'Track wallets', d:'Add a wallet with one command and give it a name.'},
      {t:'Positions overview', d:'Every open position a tracked wallet holds, on demand.'}
    ]">
      <button type="button" role="tab" :aria-selected="tab === i" @click="tab = i"
        class="flex items-start gap-4 rounded-card border px-[22px] py-5 text-left"
        :class="tab === i ? 'border-brand bg-white' : 'border-line bg-transparent hover:bg-white/60'">
        <span class="flex size-9 shrink-0 items-center justify-center rounded-[10px] text-[15px] font-bold"
          :class="tab === i ? 'bg-brand text-white' : 'bg-brand-soft text-brand'" x-text="i + 1"></span>
        <span class="flex flex-col gap-1">
          <span class="text-lg font-semibold text-ink" x-text="f.t"></span>
          <span class="text-[15px] leading-normal text-muted" x-text="f.d"></span>
        </span>
      </button>
    </template>
  </div>
  <div class="min-w-0 flex-[1_1_460px] overflow-hidden rounded-panel border border-line bg-white shadow-card">
    <!-- chat header: avatar + name + "bot" -->
    <div class="flex items-center gap-3 border-b border-line-soft px-[18px] py-3.5">
      <img src="/logo/polypings-app-icon-circle.svg" alt="" class="size-[38px]">
      <div class="flex flex-col"><strong class="text-[15px]">PolyPings</strong><span class="text-[13px] text-subtle">bot</span></div>
    </div>
    <div class="flex min-h-[300px] flex-col justify-end gap-2.5 bg-chat px-[18px] py-[22px]">
      <div x-show="tab === 0"><!-- chat bubbles for feature 1 --></div>
      <div x-show="tab === 1"><!-- chat bubbles for feature 2 --></div>
      <div x-show="tab === 2"><!-- chat bubbles for feature 3 --></div>
    </div>
  </div>
</div>
```

## Chat bubbles

Bot message (left, white) and user message (right, light blue):
```html
<div class="flex flex-col gap-2.5">
  <div class="flex justify-end">
    <div class="max-w-[84%] rounded-card bg-[#D6E4FF] px-3.5 py-3 text-[15px] shadow-bubble">/add 0x[WALLET] Whale #1</div>
  </div>
  <div class="flex justify-start">
    <div class="flex max-w-[84%] flex-col gap-1.5 rounded-card bg-white px-3.5 py-3 shadow-bubble">
      <strong class="text-sm">New trade · Whale #1</strong>
      <span class="self-start rounded-tag bg-yes px-2 py-0.5 text-xs font-bold text-ink">BUY YES</span>
      <span class="text-[15px]">[MARKET]</span>
      <span class="font-mono text-[13px] text-text">$[AMOUNT] @ [PRICE]¢</span>
    </div>
  </div>
</div>
```

## Alert card (floating, used in hero and marketing)

```html
<div class="flex w-[260px] flex-col gap-2 rounded-[14px] bg-white px-4 py-3.5 text-ink shadow-float">
  <div class="flex justify-between"><strong class="text-sm">[WALLET LABEL]</strong><span class="text-xs text-subtle">now</span></div>
  <div class="flex items-center gap-2"><span class="rounded-tag bg-yes px-2 py-0.5 text-xs font-bold">BUY YES</span><span class="text-sm">[MARKET]</span></div>
</div>
```

## Tutorial stepper

```html
<div x-data="{ step: 0, steps: [
    {t:'Open the bot', d:'Tap Add to Telegram, then press Start.'},
    {t:'Add a wallet', d:'Send /add with a Polymarket wallet address.'},
    {t:'Get pinged', d:'Alerts arrive the moment the wallet trades.'} ] }"
  class="flex flex-wrap items-stretch gap-8">
  <ol class="flex min-w-0 flex-[1_1_380px] flex-col gap-1">
    <template x-for="(s, i) in steps">
      <li class="flex gap-[18px]">
        <div class="flex flex-col items-center">
          <span class="flex size-10 shrink-0 items-center justify-center rounded-full font-bold"
            :class="i <= step ? 'bg-brand text-white' : 'bg-brand-soft text-brand'" x-text="i + 1"></span>
          <span class="min-h-5 w-0.5 flex-1" :class="i === steps.length - 1 ? 'bg-transparent' : (i < step ? 'bg-brand' : 'bg-line')"></span>
        </div>
        <button type="button" @click="step = i" :aria-pressed="step === i" class="flex flex-1 flex-col gap-1.5 pb-7 pt-1.5 text-left">
          <span class="text-xl font-semibold" :class="step === i ? 'text-brand' : 'text-ink'" x-text="s.t"></span>
          <span class="text-base leading-[1.55] text-muted" x-text="s.d"></span>
        </button>
      </li>
    </template>
    <li class="flex gap-3 pl-[58px]">
      <button type="button" @click="step = Math.max(0, step - 1)" class="rounded-[10px] border border-[#C9D7FA] bg-white px-[18px] py-[11px] text-[15px] font-semibold text-brand">Back</button>
      <button type="button" @click="step = step === steps.length - 1 ? 0 : step + 1" class="rounded-[10px] bg-brand px-5 py-3 text-[15px] font-semibold text-white"
        x-text="step === steps.length - 1 ? 'Start over' : 'Next step'"></button>
    </li>
  </ol>
  <div class="flex min-h-[340px] min-w-0 flex-[1_1_460px] flex-col justify-end gap-2.5 rounded-panel bg-chat px-[18px] py-[22px]">
    <span class="mb-auto self-center rounded-full bg-white px-3 py-1 text-[13px] font-semibold text-muted">Step <span x-text="step + 1"></span> of <span x-text="steps.length"></span></span>
    <!-- chat bubbles per step with x-show="step === N" -->
  </div>
</div>
```

## Guide card (links to a real tutorial page)

```html
<a href="/guides/proxy-wallet-vs-signer" class="flex flex-col gap-2.5 rounded-card border border-line p-6 text-ink hover:border-brand">
  <span class="text-[13px] font-semibold text-subtle">Guide · 3 min</span>
  <span class="text-[19px] font-semibold">Proxy wallet vs signer address</span>
  <span class="text-[15px] leading-normal text-muted">Why the address on Polymarket isn't the person behind it.</span>
  <span class="mt-auto text-[15px] font-semibold text-brand">Keep reading →</span>
</a>
```
Grid: `grid grid-cols-[repeat(auto-fit,minmax(260px,1fr))] gap-5`.

## Value points (3 across)

Section `bg-surface`, grid `grid-cols-[repeat(auto-fit,minmax(260px,1fr))] gap-8`, each item = Feature card with icon.

## FAQ (accordion)

```html
<div x-data="{ open: 0 }" class="flex flex-col border-t border-line">
  <template x-for="(q, i) in [
    ['Is it free?', 'Yes, up to 8 wallets while we build.'],
    ['Do I need to connect my wallet?', 'No. We only read public on-chain data.'] ]">
    <div class="border-b border-line">
      <button type="button" @click="open = open === i ? -1 : i" :aria-expanded="open === i"
        class="flex w-full items-center justify-between gap-4 px-1 py-[22px] text-left text-lg font-semibold text-ink">
        <span x-text="q[0]"></span>
        <svg class="size-5 shrink-0 transition-transform motion-reduce:transition-none" :class="open === i && 'rotate-45'" viewBox="0 0 24 24" fill="none" stroke="#1652F0" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>
      </button>
      <p x-show="open === i" class="px-1 pb-[22px] text-base leading-relaxed text-muted" x-text="q[1]"></p>
    </div>
  </template>
</div>
```

## Closing CTA

```html
<section class="px-6 pb-24">
  <div class="mx-auto flex max-w-[1152px] flex-col items-center gap-[22px] rounded-hero bg-ink px-10 py-16 text-center text-white">
    <h2 class="font-display text-[36px] font-bold leading-[1.08] tracking-[-0.03em] md:text-5xl">Never miss a whale move again</h2>
    <p class="text-lg text-on-dark-muted">Free for up to 8 wallets. Set up in under a minute.</p>
    <a href="#" class="rounded-btn bg-brand px-7 py-4 text-[17px] font-semibold text-white hover:bg-brand-hover">Add to Telegram</a>
  </div>
</section>
```

## Footer

```html
<footer class="border-t border-line-soft">
  <div class="mx-auto flex max-w-[1200px] flex-wrap justify-between gap-3 px-6 py-7 text-sm text-muted">
    <span>© PolyPings. Not affiliated with Polymarket.</span>
    <span>Alerts are information, not financial advice.</span>
  </div>
</footer>
```
Both lines are REQUIRED on every PolyPings page.

## Form field (with real label)

```html
<div class="flex min-w-0 flex-[1_1_420px] flex-col gap-2">
  <label for="addr" class="text-sm font-semibold text-on-dark">Wallet or Polymarket profile address</label>
  <input id="addr" type="text" placeholder="0x…" autocomplete="off" spellcheck="false"
    class="rounded-btn border border-line-dark bg-ink-2 px-4 py-[15px] font-mono text-base text-white placeholder:text-[#8A96B0] focus:border-signal focus:outline-none">
</div>
```

## Mono data line

Any address, hash, price, size: `font-mono`. Shorten addresses as `0x7a3f…c91e` (first 6, last 4) with the full value in `title` and a copy button.

## Logo lockup in HTML

Prefer the SVG files in `assets/logo/`. If text is needed (e.g. dynamic size), the wordmark is
Inter Tight 700, letter-spacing -0.035em, "poly" in ink (or white on dark), "pings" in brand (or link-dark on dark).
The green dot on the "i" exists only in the SVG files; text versions don't need it.
