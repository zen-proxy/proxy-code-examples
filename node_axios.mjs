// Axios through an authenticated proxy, for both http:// and https:// sites.
//
//   npm install axios https-proxy-agent http-proxy-agent
//   export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
//   node node_axios.mjs
import axios from 'axios';
import { HttpProxyAgent } from 'http-proxy-agent';
import { HttpsProxyAgent } from 'https-proxy-agent';

const testUrl = process.env.TEST_URL ?? 'https://ipinfo.io/json';
const proxyUrl = process.env.PROXY_URL;

const client = axios.create({
	httpAgent: new HttpProxyAgent(proxyUrl),
	httpsAgent: new HttpsProxyAgent(proxyUrl),
	proxy: false, // the agents do the work: stop axios adding its own proxy on top
	timeout: 30_000
});

const { data } = await client.get(testUrl);
console.log(data.ip, data.country ?? '');
