"""Check a list of proxies: does each one connect, what is its exit IP, how fast is it?

proxies.txt holds one proxy per line, in any of these formats:

    HOST:PORT:USERNAME:PASSWORD
    USERNAME:PASSWORD@HOST:PORT
    http://USERNAME:PASSWORD@HOST:PORT

    pip install requests
    python python_check_proxies.py proxies.txt
"""
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote, urlsplit

import requests

TEST_URL = os.environ.get("TEST_URL", "https://ipinfo.io/json")


def to_url(line):
    """Turn any of the three formats above into a proxy URL."""
    line = line.strip()
    if "://" in line:
        return line
    parts = line.split(":", 3)
    if len(parts) == 4 and parts[1].isdigit():
        host, port, username, password = parts
        return f"http://{quote(username, safe='')}:{quote(password, safe='')}@{host}:{port}"
    if "@" in line:
        return f"http://{line}"
    raise ValueError("not a proxy line")


def explain(error):
    text = str(error)
    if "407" in text:
        return "wrong username or password (407)"
    if isinstance(error, requests.exceptions.Timeout):
        return "timed out"
    if isinstance(error, requests.exceptions.ProxyError):
        return "could not connect to the proxy"
    return type(error).__name__


def check(line):
    try:
        proxy = to_url(line)
        name = "{0.hostname}:{0.port}".format(urlsplit(proxy))  # no password in the output
    except ValueError:
        return False, "?", "not a proxy line"
    start = time.perf_counter()
    try:
        response = requests.get(TEST_URL, proxies={"http": proxy, "https": proxy}, timeout=20)
        if response.status_code == 407:
            return False, name, "wrong username or password (407)"
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError) as error:
        return False, name, explain(error)
    ms = (time.perf_counter() - start) * 1000
    return True, name, f"{data['ip']:<39} {data.get('country', '??'):<3} {ms:>5.0f} ms  {data.get('org', '')}"


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "proxies.txt"
    with open(path, encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    with ThreadPoolExecutor(max_workers=10) as pool:
        results = list(pool.map(check, lines))
    for ok, name, detail in results:
        print("OK  " if ok else "FAIL", f"{name:<28}", detail)
    working = sum(ok for ok, _, _ in results)
    print(f"\n{working} of {len(results)} working")
    sys.exit(0 if working == len(results) else 1)
