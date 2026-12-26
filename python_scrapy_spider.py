"""A Scrapy spider that sends every request through your proxy.

    pip install scrapy
    export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
    scrapy runspider python_scrapy_spider.py
"""
import os

import scrapy


class IpSpider(scrapy.Spider):
    name = "ip"
    custom_settings = {
        "CONCURRENT_REQUESTS": 4,
        "DOWNLOAD_TIMEOUT": 30,
        "RETRY_TIMES": 3,
        "LOG_LEVEL": "WARNING",
    }

    async def start(self):
        url = os.environ.get("TEST_URL", "https://ipinfo.io/json")
        for _ in range(3):
            # Scrapy's built-in HttpProxyMiddleware reads meta["proxy"] and
            # turns the username and password into the right header.
            yield scrapy.Request(url, meta={"proxy": os.environ["PROXY_URL"]}, dont_filter=True)

    def parse(self, response):
        print(response.json()["ip"])
