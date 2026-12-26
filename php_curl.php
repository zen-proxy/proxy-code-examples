<?php
// One request through an authenticated proxy with PHP's cURL extension.
//
//   export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
//   php php_curl.php

$testUrl = getenv('TEST_URL') ?: 'https://ipinfo.io/json';
$proxy = parse_url(getenv('PROXY_URL') ?: '');
if (empty($proxy['host']) || empty($proxy['port'])) {
    exit("Set PROXY_URL to http://USERNAME:PASSWORD@HOST:PORT\n");
}

$ch = curl_init($testUrl);
curl_setopt_array($ch, [
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 30,
    CURLOPT_PROXY => $proxy['host'],
    CURLOPT_PROXYPORT => $proxy['port'],
    CURLOPT_PROXYUSERNAME => rawurldecode($proxy['user'] ?? ''),
    CURLOPT_PROXYPASSWORD => rawurldecode($proxy['pass'] ?? ''),
]);

$body = curl_exec($ch);
if ($body === false) {
    exit('Request failed: ' . curl_error($ch) . "\n");
}
$data = json_decode($body, true);
echo $data['ip'] ?? 'no IP in the answer', ' ', $data['country'] ?? '', "\n";
