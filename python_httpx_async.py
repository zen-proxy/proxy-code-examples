"""Several requests at once with HTTPX.

    pip install httpx
    export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
    python python_httpx_async.py
"""
import asyncio
import os

import httpx

PROXY_URL = os.environ["PROXY_URL"]
TEST_URL = os.environ.get("TEST_URL", "https://ipinfo.io/json")


async def fetch_ip(limit):
    async with limit:
        # A new client per request opens a new connection, so a rotating proxy
        # can give each request its own IP. Reuse one client to keep an IP.
        async with httpx.AsyncClient(proxy=PROXY_URL, timeout=30) as client:
            response = await client.get(TEST_URL)
            response.raise_for_status()
            return response.json()["ip"]


async def main():
    limit = asyncio.Semaphore(5)  # at most 5 requests at the same time
    for ip in await asyncio.gather(*(fetch_ip(limit) for _ in range(5))):
        print(ip)


asyncio.run(main())
