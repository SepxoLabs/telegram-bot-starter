#!/usr/bin/env python3
"""Telegram Business Bot Starter by Sepxo Labs.

A small, dependency-free starter bot for a small business: greeting,
price list, contact card and a friendly fallback. Python standard
library only, long polling, no web server needed.

Usage:
    export TELEGRAM_BOT_TOKEN="123456:your-token-from-BotFather"
    python3 bot.py

Offline check (no token, no network):
    python3 bot.py --selftest
"""

import json
import os
import sys
import time
import urllib.request

SHOP_NAME = os.environ.get("SHOP_NAME", "Your Shop")
PRICE_LIST = os.environ.get(
    "PRICE_LIST",
    "Website starter: from 5,900,000 VND\nLanding page: from 1,500,000 VND",
)
CONTACT = os.environ.get(
    "CONTACT",
    "Zalo / phone: +84 925 888 222\nEmail: hello@sepxolabs.com\nWeb: https://sepxolabs.com",
)


def reply_for(text: str) -> str:
    """Return the bot reply for one incoming message text."""
    t = (text or "").strip().lower()
    if t.startswith("/start"):
        return (
            f"Hello, welcome to {SHOP_NAME}.\n"
            "Send /price for our price list, /contact to reach a human, "
            "or just type your question."
        )
    if t.startswith("/help"):
        return "Commands: /start, /price, /contact. Anything else is forwarded as a question."
    if t.startswith("/price"):
        return PRICE_LIST
    if t.startswith("/contact"):
        return CONTACT
    if any(word in t for word in ("price", "gia", "giá", "cost")):
        return PRICE_LIST
    if any(word in t for word in ("contact", "lien he", "liên hệ", "zalo", "phone")):
        return CONTACT
    return (
        "Thanks for your message. A human will reply soon. "
        "For a faster answer send /contact."
    )


def api(token: str, method: str, payload: dict) -> dict:
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/{method}",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=40) as resp:
        return json.loads(resp.read().decode())


def run(token: str) -> None:
    offset = 0
    print(f"{SHOP_NAME} bot is running. Press Ctrl+C to stop.")
    while True:
        try:
            data = api(token, "getUpdates", {"offset": offset, "timeout": 30})
        except Exception as exc:  # network hiccup: wait and retry
            print(f"poll error: {exc}", file=sys.stderr)
            time.sleep(5)
            continue
        for update in data.get("result", []):
            offset = update["update_id"] + 1
            message = update.get("message") or {}
            chat_id = (message.get("chat") or {}).get("id")
            if chat_id is None:
                continue
            api(token, "sendMessage",
                {"chat_id": chat_id, "text": reply_for(message.get("text", ""))})


def selftest() -> int:
    cases = {
        "/start": "welcome",
        "/price": "5,900,000",
        "gia bao nhieu": "5,900,000",
        "/contact": "hello@sepxolabs.com",
        "hello there": "human will reply",
    }
    for text, expected in cases.items():
        got = reply_for(text)
        assert expected in got, f"{text!r} -> {got!r}, expected {expected!r}"
        print(f"ok  {text!r} -> {got.splitlines()[0]}")
    print("selftest passed: 5/5")
    return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        raise SystemExit(selftest())
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    if not token:
        print("Set TELEGRAM_BOT_TOKEN first (get one from @BotFather).", file=sys.stderr)
        raise SystemExit(2)
    run(token)
