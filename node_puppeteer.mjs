// A real browser behind an authenticated proxy, with Puppeteer.
//
//   npm install puppeteer
//   export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
//   node node_puppeteer.mjs
import puppeteer from 'puppeteer';

const testUrl = process.env.TEST_URL ?? 'https://ipinfo.io/json';
const proxyUrl = new URL(process.env.PROXY_URL);

const browser = await puppeteer.launch({
	// Chrome ignores a username and password here: page.authenticate() sends them.
	args: [`--proxy-server=${proxyUrl.origin}`]
});
try {
	const page = await browser.newPage();
	await page.authenticate({
		username: decodeURIComponent(proxyUrl.username),
		password: decodeURIComponent(proxyUrl.password)
	});
	await page.goto(testUrl, { timeout: 60_000 });
	console.log(await page.evaluate(() => document.body.innerText));
} finally {
	await browser.close();
}
