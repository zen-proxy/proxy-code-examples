"""A real browser behind an authenticated proxy, with Playwright.

    pip install playwright
    playwright install chromium
    export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
    python python_playwright.py
"""
import os
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright

TEST_URL = os.environ.get("TEST_URL", "https://ipinfo.io/json")
parts = urlsplit(os.environ["PROXY_URL"])

# Playwright takes the username and password as separate fields, not in the URL.
proxy = {
    "server": f"{parts.scheme}://{parts.hostname}:{parts.port}",
    "username": unquote(parts.username or ""),
    "password": unquote(parts.password or ""),
}

with sync_playwright() as p:
    browser = p.chromium.launch(proxy=proxy)
    page = browser.new_page()
    page.goto(TEST_URL, timeout=60_000)
    print(page.inner_text("body"))
    browser.close()
