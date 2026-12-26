"""One request through an authenticated proxy with requests.

    pip install requests
    export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
    python python_requests.py
"""
import os

import requests

PROXY_URL = os.environ["PROXY_URL"]
TEST_URL = os.environ.get("TEST_URL", "https://ipinfo.io/json")

# Both keys point to the same http:// address. The key is the scheme of the site
# you visit; the value is how to reach the proxy. HTTPS traffic stays encrypted
# end to end inside the tunnel.
proxies = {"http": PROXY_URL, "https": PROXY_URL}

response = requests.get(TEST_URL, proxies=proxies, timeout=30)
response.raise_for_status()
data = response.json()
print(data["ip"], data.get("country", ""))
