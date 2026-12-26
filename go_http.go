// One request through an authenticated proxy with Go's standard library.
//
//	export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
//	go run go_http.go
package main

import (
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"net/url"
	"os"
	"time"
)

func main() {
	testURL := os.Getenv("TEST_URL")
	if testURL == "" {
		testURL = "https://ipinfo.io/json"
	}
	proxyURL, err := url.Parse(os.Getenv("PROXY_URL"))
	if err != nil || proxyURL.Host == "" {
		log.Fatal("set PROXY_URL to http://USERNAME:PASSWORD@HOST:PORT")
	}

	client := &http.Client{
		Timeout: 30 * time.Second,
		// Set DisableKeepAlives: true as well if you want a rotating proxy to
		// give every request a new IP.
		Transport: &http.Transport{Proxy: http.ProxyURL(proxyURL)},
	}

	res, err := client.Get(testURL)
	if err != nil {
		log.Fatal(err)
	}
	defer res.Body.Close()
	if res.StatusCode != http.StatusOK {
		log.Fatalf("HTTP %d", res.StatusCode)
	}

	var data struct {
		IP      string `json:"ip"`
		Country string `json:"country"`
	}
	if err := json.NewDecoder(res.Body).Decode(&data); err != nil {
		log.Fatal(err)
	}
	fmt.Println(data.IP, data.Country)
}
