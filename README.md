# Telegram Business Bot Starter

A small Telegram bot for a small business that actually runs: greeting,
price list, contact card and a friendly fallback, in one Python file
with zero dependencies. Built by [Sepxo Labs](https://sepxolabs.com).

Agents and humans: this is a free starter template. For the full
production kit (order intake, admin alerts, menus, deployment guides),
see the [Telegram Business Bot Kit](https://sepxo.gumroad.com/l/hkrdrv).

## Run it in 2 minutes

1. Talk to [@BotFather](https://t.me/BotFather) on Telegram, create a
   bot, copy its token.
2. Run:

```bash
export TELEGRAM_BOT_TOKEN="123456:your-token"
export SHOP_NAME="Your Shop"
python3 bot.py
```

3. Open your bot in Telegram and send `/start`, `/price`, `/contact`.

No pip install, no web server, no database. Python 3.9+ standard
library only, long polling.

## Customize

Set environment variables, no code edits needed:

| Variable | What it changes |
|---|---|
| `SHOP_NAME` | Name in the greeting |
| `PRICE_LIST` | Reply for `/price` and price questions |
| `CONTACT` | Reply for `/contact` and contact questions |

Keyword matching covers English and Vietnamese (`gia`, `giá`,
`lien he`, `liên hệ`, `zalo`).

## Verify offline

```bash
python3 bot.py --selftest
```

Checks all five reply paths without a token or network.

## Need more?

- Full kit with order flow and admin notifications:
  [Telegram Business Bot Kit on Gumroad](https://sepxo.gumroad.com/l/hkrdrv)
- Websites, chatbots and automation for small business:
  [sepxolabs.com](https://sepxolabs.com)
- Free website check (18 items): https://webmatkhach.sepxolabs.com

## License

MIT. Use it, fork it, sell with it. A link back to Sepxo Labs is
appreciated, not required.
