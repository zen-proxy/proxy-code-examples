"""Spread requests over a list of proxies, and retry failures on another one.

proxies.txt holds one proxy URL per line:

    http://USERNAME:PASSWORD@HOST:PORT

    pip install requests
    python python_requests_retry.py proxies.txt
"""
import itertools
import os
import sys
import time

import requests

TEST_URL = os.environ.get("TEST_URL", "https://ipinfo.io/json")
RETRY_STATUS = {429, 500, 502, 503, 504}


def load_proxies(path):
    with open(path, encoding="utf-8") as f:
        proxies = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    if not proxies:
        raise SystemExit(f"No proxies found in {path}")
    return proxies


def get(url, pool, attempts=4, timeout=30):
    """GET url, moving to the next proxy after each failure."""
    last_error = None
    for attempt in range(attempts):
        proxy = next(pool)
        try:
            # requests.get() opens a new connection each time, so a rotating
            # proxy also gives you a new IP on every attempt.
            response = requests.get(url, proxies={"http": proxy, "https": proxy}, timeout=timeout)
            if response.status_code not in RETRY_STATUS:
                return response
            last_error = f"HTTP {response.status_code}"
        except requests.RequestException as error:
            last_error = type(error).__name__  # never print the error itself: it can contain the proxy password
        time.sleep(min(2**attempt, 10))
    raise RuntimeError(f"Failed after {attempts} attempts, last error: {last_error}")


if __name__ == "__main__":
    pool = itertools.cycle(load_proxies(sys.argv[1] if len(sys.argv) > 1 else "proxies.txt"))
    for _ in range(3):
        print(get(TEST_URL, pool).json()["ip"])
