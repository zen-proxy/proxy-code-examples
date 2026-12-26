// One request through an authenticated proxy with undici.
//
//   npm install undici
//   export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
//   node node_undici_fetch.mjs
import { ProxyAgent, fetch } from 'undici';

const testUrl = process.env.TEST_URL ?? 'https://ipinfo.io/json';
const proxyUrl = new URL(process.env.PROXY_URL);

// undici takes the username and password as a header, so take them out of the URL.
const login = `${decodeURIComponent(proxyUrl.username)}:${decodeURIComponent(proxyUrl.password)}`;
const agent = new ProxyAgent({
	uri: proxyUrl.origin,
	token: `Basic ${Buffer.from(login).toString('base64')}`
});

const response = await fetch(testUrl, { dispatcher: agent, signal: AbortSignal.timeout(30_000) });
if (!response.ok) throw new Error(`HTTP ${response.status}`);
const data = await response.json();
console.log(data.ip, data.country ?? '');

await agent.close();
