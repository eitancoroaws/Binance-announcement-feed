import asyncio
import json
import os
import ssl
import sys
import time
from datetime import datetime, timezone

URL = os.environ.get("FEED_URL", "wss://52.197.167.76:8765")
TOKEN = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("FEED_TOKEN", "")
RETRY_SECONDS = [1, 2, 5, 10, 30, 60]


def on_announcement(title, symbols, received):
    print(f"{received:%Y-%m-%d %H:%M:%S.%f} UTC | {title} | {', '.join(symbols) or '-'}", flush=True)


async def listen():
    import websockets

    tls = ssl.create_default_context()
    tls.check_hostname = False
    tls.verify_mode = ssl.CERT_NONE
    async with websockets.connect(URL, ssl=tls, ping_interval=None, max_size=None) as ws:
        await ws.send(TOKEN)
        print("connected, waiting for announcements", flush=True)
        async for raw in ws:
            received = datetime.now(timezone.utc)
            message = json.loads(raw)
            kind = message.get("type")
            if kind == "announcement":
                title = message.get("title", "announcement detected (speed trial: no title)")
                on_announcement(title, message.get("symbols", []), received)
            elif kind == "expired":
                sys.exit("Token expired. Renew it on Telegram: @BinanceAnnouncementFeed")


async def main():
    failures = 0
    while True:
        started = time.monotonic()
        try:
            await listen()
            reason = "closed by the server"
        except ImportError:
            sys.exit("Missing package. Run: pip install websockets")
        except Exception as error:
            reason = f"{type(error).__name__}: {error}"
        if time.monotonic() - started > 60:
            failures = 0
        wait = RETRY_SECONDS[min(failures, len(RETRY_SECONDS) - 1)]
        failures += 1
        print(f"disconnected ({reason}), retrying in {wait} s", flush=True)
        await asyncio.sleep(wait)


if __name__ == "__main__":
    if not TOKEN:
        sys.exit("Usage: python listener.py YOUR_TOKEN\nGet a token on Telegram: @BinanceAnnouncementFeed")
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
