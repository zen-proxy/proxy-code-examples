// A real browser behind an authenticated proxy, with Playwright.
//
//   npm install playwright
//   npx playwright install chromium
//   export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
//   node node_playwright.mjs
import { chromium } from 'playwright';

const testUrl = process.env.TEST_URL ?? 'https://ipinfo.io/json';
const proxyUrl = new URL(process.env.PROXY_URL);

const browser = await chromium.launch({
	// Playwright takes the username and password as separate fields, not in the URL.
	proxy: {
		server: proxyUrl.origin,
		username: decodeURIComponent(proxyUrl.username),
		password: decodeURIComponent(proxyUrl.password)
	}
});
try {
	const page = await browser.newPage();
	await page.goto(testUrl, { timeout: 60_000 });
	console.log(await page.innerText('body'));
} finally {
	await browser.close();
}
