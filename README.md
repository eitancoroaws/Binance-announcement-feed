# Binance Announcement Feed

**The fastest Binance announcement detection and signal broadcast system on the planet.**

Real-time detection of every Binance announcement — new listings, delistings, futures launches, margin additions, HODLer airdrops, delivered to you before the market moves.

**[Pricing](#pricing)** · **[Documentation](https://binance-announcement-feed.gitbook.io/v4/)** · **[Free Telegram channel](https://t.me/Binance_Announcement_Feed)** · **[Get a token](https://t.me/BinanceAnnouncementFeed)**

---

## Why Speed Matters

When Binance publishes a new listing, the market reacts within milliseconds. Tokens move 20%, 50%, 200% in the minutes that follow. The edge is not in knowing it happened, it is in knowing it first.

Most people find out through official Binance sources (Telegram, Twitter, website...). By then the move is over.

We built the infrastructure to fix that.

---

## Performance
- **< 1ms** WebSocket signal delivery to subscribers
- **Sub-0.25ms** network latency to Binance infrastructure
- **24.9x** faster detection inner loop vs naive JSON parsing approach

These are production numbers, logged with nanosecond precision on every event.

---

## Infrastructure

Co-located in **AWS ap-northeast-1 (Tokyo)**, physically adjacent to Binance's CloudFront point of presence. Traffic stays on the AWS backbone, no public internet between our detection layer and the signal source.

Built on an event-driven, persistent connection architecture. No polling. No periodic checks. Zero idle latency between the moment Binance publishes and the moment we react.

---

## Examples of Events

| Event | Direction |
|-------|-----------|
| Binance new spot listing | 🟢 Bullish |
| Binance new futures listing | 🟢 Bullish |
| Binance delisting notice | 🔴 Bearish |
| Binance futures delisting | 🔴 Bearish |
| Binance HODLer airdrop | 🟢 Bullish |

And much more...

---

## Signal Feed

### Free — Telegram

Every detected Binance announcement posted in real-time.

**[t.me/Binance_Announcement_Feed](https://t.me/Binance_Announcement_Feed)**

### Paid — WebSocket

Token-authenticated WebSocket feed for algorithmic traders and firms. Structured JSON payload with nanosecond server timestamp on every event. Measure your exact end-to-end latency on every signal.

As a small example in the TG channel we posted the following news:
📢 Binance Will Delist COS, D, HIGH, MBOX on 2026–06–19
⚪ Impact: Extreme
⏱ 07:00:09.836 UTC
One of our WebSocket users got the following results:
<img width="588" height="989" alt="image" src="https://github.com/user-attachments/assets/33979e9f-81cc-4206-9d61-22203cc88d49" />

Contact **[@BinanceAnnouncementFeed](https://t.me/BinanceAnnouncementFeed)** for WebSocket access.

---

## Pricing

| | Speed trial | Standard | Premium |
|---|---|---|---|
| **Price** | **Free**, 7 days | from $73/month | from $110/month |
| **1 month** | – | **$130** | **$195** |
| **3 months** | – | **$350** ($117/month) | **$525** ($175/month) |
| **6 months** | – | **$650** ($108/month) | **$975** ($163/month) |
| **1 year** | – | **$880** ($73/month) | **$1,320** ($110/month) |
| **Signal** | ✅ | ✅ | ✅ |
| **Title** | – | ✅ | ✅ |
| **Coin symbols** | – | ✅ | ✅ |
| **Added delay** | none | +10 ms | none |

The speed trial sends a signal the moment an announcement is detected, without the title, so you can time the feed yourself. It can be renewed twice (21 days in total, per person).

---

## Quick Start

Get a token from **[@BinanceAnnouncementFeed](https://t.me/BinanceAnnouncementFeed)**, then run the listener from this repository:

```bash
pip install websockets
python listener.py YOUR_TOKEN
```

Every announcement arrives as one JSON message:

```json
{
  "type": "announcement",
  "title": "Binance Will List Monad (MON) with Seed Tag Applied",
  "symbols": ["MON"]
}
```

Examples in Python, C++, Node.js, Go, Rust and Java are in the [documentation](https://binance-announcement-feed.gitbook.io/v4/code-examples).

---

## What's Coming Next


Multi-exchange coverage — OKX, Bybit, Coinbase, Upbit, Bithumb and more. Same sub-millisecond detection, extended to every major exchange that moves markets on announcement events.
Webhook delivery — push signals directly to your endpoint without maintaining a persistent WebSocket connection.
