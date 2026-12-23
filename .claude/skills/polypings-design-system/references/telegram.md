# Telegram bot design

The bot is a product surface too. Same voice, same colour meaning (🟢 = buy/yes, 🔴 = sell/no).

## Profile (BotFather)

| Setting | Command | Limit | PolyPings text |
|---|---|---|---|
| Name | `/setname` | 64 | `PolyPings: Polymarket Alerts` (brand first, keyword second; ~20 chars show in chat list) |
| About | `/setabouttext` | 120 | `Real-time alerts when any Polymarket wallet trades. Free for up to 8 wallets. Guides: [DOMAIN]` |
| Description | `/setdescription` | 512 | see below |
| Description picture | `/setdescriptionpic` | 640×360 | `assets` from the logo pack: telegram/…-description-picture-640x360.png |
| Avatar | `/setuserpic` | 640×640 square | app-icon square (Telegram crops to a circle itself) |
| Commands | `/setcommands` | — | see below |

Description template (shown before Start):
```
Get a ping the moment a Polymarket wallet trades.

How it works:
1. Press Start
2. Send /add with any Polymarket wallet address
3. Get every buy and sell here, seconds after it fills on-chain

✓ No sign-up, no wallet connection: public data only
✓ See open positions with /positions
✓ Free for up to 8 wallets

Guides: [DOMAIN]
```

Commands template (`command - description`, description starts with a verb):
```
start - Start and see how it works
add - Track a wallet: /add 0x... name
list - Your tracked wallets
positions - Open positions of a wallet
remove - Stop tracking a wallet
help - Guides and support
```

## Message formats (HTML parse mode)

Alert (always this exact shape so users learn to scan it):
```
🟢 <b>BUY YES</b> · <b>Whale #1</b>
[MARKET TITLE]
<code>$12,400 @ 63¢</code>
```
Buttons under it (inline keyboard, one row): `View on Polymarket` (URL) · `Positions` (callback) · `🔕 Mute` (callback).

Welcome (`/start`):
```
<b>Welcome to PolyPings</b> 🐋
Follow any Polymarket wallet and get a ping on every trade.

Send /add followed by a wallet address to start.
```
Buttons: `➕ Add your first wallet` · `📖 How it works` (URL to /guides).

Confirmation: `Now tracking <b>Whale #1</b>. [N] of 8 wallets used.`
Empty state: never "No data." Say what to do: `You're not tracking any wallets yet.` + button `➕ Add a wallet`.
Error: plain cause + fix: `That doesn't look like a wallet address. It should start with 0x and be 42 characters.`

## Interaction rules

1. Buttons over typed commands wherever possible.
2. Settings and menus EDIT the existing message (`editMessageText`) instead of sending new ones; alerts stay visible.
3. One emoji at the start of a line at most, only from this set: 🟢 🔴 🐋 ➕ 📖 🔕 ✓. No emoji walls.
4. Numbers and addresses in `<code>` (monospace, tap to copy).
5. Every alert answers: who, what side, which market, how much, at what price.
6. Deep links for tracking sources: `t.me/<bot>?start=<source>`.
7. Payments for digital features use Telegram Stars.
