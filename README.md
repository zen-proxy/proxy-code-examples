# Proxy code examples

Working examples for sending requests through an HTTP proxy that needs a username and password, in Python, Node.js, Go, PHP and curl. Each file runs on its own: copy it, set one variable and go.

They work with any HTTP proxy. We're [ZenProxy](https://zenproxy.io), a proxy provider, and we wrote them for our customers.

## Quick start

```bash
export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
python python_requests.py
```

It prints the IP address and country the website saw. If that's your proxy's IP and not your own, it works.

On Windows PowerShell, set the variable like this instead:

```powershell
$env:PROXY_URL = "http://USERNAME:PASSWORD@HOST:PORT"
```

## The examples

| File | What it does | Install |
|---|---|---|
| [python_requests.py](python_requests.py) | One request with requests | `pip install requests` |
| [python_requests_retry.py](python_requests_retry.py) | Spreads requests over a list of proxies and retries on another one | `pip install requests` |
| [python_httpx_async.py](python_httpx_async.py) | Several requests at once with HTTPX | `pip install httpx` |
| [python_aiohttp_async.py](python_aiohttp_async.py) | Several requests at once with aiohttp | `pip install aiohttp` |
| [python_scrapy_spider.py](python_scrapy_spider.py) | A Scrapy spider behind a proxy | `pip install scrapy` |
| [python_playwright.py](python_playwright.py) | A real browser with Playwright | `pip install playwright` |
| [python_check_proxies.py](python_check_proxies.py) | Tests a whole proxy list: working or not, exit IP, country, speed | `pip install requests` |
| [node_undici_fetch.mjs](node_undici_fetch.mjs) | `fetch` with undici | `npm install undici` |
| [node_axios.mjs](node_axios.mjs) | Axios, for http and https sites | `npm install axios https-proxy-agent http-proxy-agent` |
| [node_playwright.mjs](node_playwright.mjs) | A real browser with Playwright | `npm install playwright` |
| [node_puppeteer.mjs](node_puppeteer.mjs) | A real browser with Puppeteer | `npm install puppeteer` |
| [go_http.go](go_http.go) | Go, standard library only | none |
| [php_curl.php](php_curl.php) | PHP with cURL | none |
| [curl.sh](curl.sh) | curl in the terminal | none |

## Test a list of proxies

Put one proxy per line in `proxies.txt`, then run the checker:

```bash
python python_check_proxies.py proxies.txt
```

```text
OK   192.0.2.10:8080              203.0.113.7                             US    412 ms  AS64500 Example ISP
FAIL 192.0.2.11:8080              wrong username or password (407)
FAIL 192.0.2.12:8080              could not connect to the proxy

1 of 3 working
```

It reads all three common formats:

```text
HOST:PORT:USERNAME:PASSWORD
USERNAME:PASSWORD@HOST:PORT
http://USERNAME:PASSWORD@HOST:PORT
```

It never prints your passwords.

## New IP every time, or the same IP?

That depends on the proxy, and on whether your code reuses its connection.

- **Rotating proxy:** you get a new IP on each new connection. If your code keeps a connection open, requests on it share one IP. Open a new connection per request when you want a new IP each time.
- **Sticky proxy:** you keep one IP for a set time, even across connections.
- **Static proxy:** each line in your list is one fixed IP. To spread requests, pick a different line, as `python_requests_retry.py` does.

There's more in [rotating vs sticky proxies](https://zenproxy.io/learn/rotating-vs-sticky-proxies).

## When it doesn't work

| What you see | What it usually means |
|---|---|
| `407 Proxy Authentication Required` | The username or password is wrong, or wasn't sent |
| `SSLError ... WRONG_VERSION_NUMBER` | The proxy address starts with `https://`. Change it to `http://`, even for https sites |
| Connection refused | Wrong host or port, or the plan has ended |
| The browser asks for a login, or shows a blank page | The username and password have to go in separate fields, as in the Playwright and Puppeteer examples |
| A password with `@`, `:` or `/` breaks the address | Encode it first: `urllib.parse.quote(password, safe="")` in Python, `encodeURIComponent(password)` in JavaScript |

The [proxy error guide](https://zenproxy.io/integrations/proxy-errors) covers the rest.

## Keep your login safe

Keep the proxy address in an environment variable or a file that isn't in your repository. Never commit it.

## Step-by-step guides

[Python requests](https://zenproxy.io/integrations/python) · [HTTPX](https://zenproxy.io/integrations/python-httpx) · [aiohttp](https://zenproxy.io/integrations/python-aiohttp) · [Scrapy](https://zenproxy.io/integrations/scrapy) · [Playwright](https://zenproxy.io/integrations/playwright) · [Puppeteer](https://zenproxy.io/integrations/puppeteer) · [Node.js](https://zenproxy.io/integrations/nodejs) · [Axios](https://zenproxy.io/integrations/nodejs-axios) · [Go](https://zenproxy.io/integrations/golang) · [PHP](https://zenproxy.io/integrations/php) · [curl](https://zenproxy.io/integrations/curl)

## Tested with

Every file was run against a password-protected proxy on 26 December 2026 with Python 3.13, Node.js 22, Go 1.24, PHP 8.3 and curl 8.5.

Follow the rules of the websites you visit and the laws where you are.

Released under the [MIT License](LICENSE).
