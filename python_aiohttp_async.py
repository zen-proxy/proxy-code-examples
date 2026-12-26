"""Several requests at once with aiohttp.

    pip install aiohttp
    export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
    python python_aiohttp_async.py
"""
import asyncio
import os

import aiohttp

PROXY_URL = os.environ["PROXY_URL"]
TEST_URL = os.environ.get("TEST_URL", "https://ipinfo.io/json")


async def fetch_ip(session):
    async with session.get(TEST_URL, proxy=PROXY_URL) as response:
        response.raise_for_status()
        return (await response.json(content_type=None))["ip"]


async def main():
    # force_close=True opens a new connection for each request, so a rotating
    # proxy can give each one its own IP. Leave it out to keep connections open.
    connector = aiohttp.TCPConnector(limit=5, force_close=True)
    timeout = aiohttp.ClientTimeout(total=30)
    async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
        for ip in await asyncio.gather(*(fetch_ip(session) for _ in range(5))):
            print(ip)


asyncio.run(main())
