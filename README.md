# CoinMarketCap Scraper API

Scrape CoinMarketCap with a JSON API. This repo has working Python examples for DataGuru's CoinMarketCap scraper APIs: CoinMarketCap Coin Details and CoinMarketCap Coin Listings.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0006 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## CoinMarketCap APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [CoinMarketCap Coin Details](#coinmarketcap-coin-details) | Get a cryptocurrency's details from its CoinMarketCap page, including USD price, rank, market cap, volume, price changes, 24h/52-week/all-time highs and lows, supply, contract addresses, links, tags and description. | $0.0006 | [https://dataguru.cc/apis/coinmarketcap-coin-details/](https://dataguru.cc/apis/coinmarketcap-coin-details/) |
| [CoinMarketCap Coin Listings](#coinmarketcap-coin-listings) | Get CoinMarketCap's ranked cryptocurrency list with each coin's price, market cap, 24h volume, supply and 1h/24h/7d/30d/1y price changes in your chosen currency. | $0.0006 | [https://dataguru.cc/apis/coinmarketcap-coin-listings/](https://dataguru.cc/apis/coinmarketcap-coin-listings/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/coinmarketcap-scraper-api.git
cd coinmarketcap-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py coinmarketcap-coin-details
```

## Examples

Every example covers all 2 CoinMarketCap APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O coinmarketcap.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### CoinMarketCap Coin Details

Get a cryptocurrency's details from its CoinMarketCap page, including USD price, rank, market cap, volume, price changes, 24h/52-week/all-time highs and lows, supply, contract addresses, links, tags and description.

- Endpoint: `POST https://api.dataguru.cc/api/v1/coinmarketcap/coins/details`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/coinmarketcap-coin-details/
- Documentation: https://dataguru.cc/documentation/coinmarketcap-coin-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `coin_url` | string | yes | Full CoinMarketCap coin URL (e.g. https://coinmarketcap.com/currencies/bitcoin/). |

**Response fields:** `id`, `name`, `symbol`, `slug`, `url`, `logo`, `category`, `status`, `currency`, `rank`, `price`, `percent_change_1h`, `percent_change_24h`, `percent_change_7d`, `percent_change_30d`, `percent_change_1y`, `percent_change_ytd`, `market_cap`, `market_cap_change_24h`, `fully_diluted_market_cap`, `market_cap_dominance`, `volume_24h`, `volume_change_24h`, `volume_rank`, `low_24h`, `high_24h`, `low_52w`, `high_52w`, `all_time_high`, `all_time_high_date`, `all_time_low`, `all_time_low_date`, `circulating_supply`, `total_supply`, `max_supply`, `holder_count`, `watchlist_count`, `date_added`, `date_launched`, `last_updated`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/coinmarketcap/coins/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"coin_url": "https://coinmarketcap.com/currencies/bitcoin/"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "id": 1975,
  "name": "Chainlink",
  "symbol": "LINK",
  "slug": "chainlink",
  "url": "https://coinmarketcap.com/currencies/chainlink/",
  "logo": "https://s2.coinmarketcap.com/static/img/coins/64x64/1975.png",
  "category": "token",
  "status": "active",
  "currency": "USD",
  "rank": 14,
  "price": 6.956750949411708,
  "percent_change_1h": 0.416132899291,
  "percent_change_24h": -2.991877005402,
  "percent_change_7d": -6.911768554352,
  "percent_change_30d": -25.441161538565,
  "percent_change_1y": -48.870708058055,
  "percent_change_ytd": -44.727,
  "market_cap": 5334784259.809651,
  "market_cap_change_24h": -2.991877005402,
  "fully_diluted_market_cap": 6956750949.41,
  "market_cap_dominance": 0.3183,
  "volume_24h": 242863442.77576748,
  "volume_change_24h": 68.49676506901,
  "volume_rank": 30,
  "low_24h": 6.743008551457383,
  "high_24h": 7.267701143240762,
  "low_52w": 6.743008551457383,
  "high_52w": 15.743939944272617,
  "all_time_high": 52.87608912,
  "all_time_high_date": "2021-05-10T00:09:09.000Z",
  "all_time_low": 0.1262969970703125,
  "all_time_low_date": "2017-09-23T16:04:28.000Z",
  "circulating_supply": 766849970.424884,
  "total_supply": 1000000000.0,
  "max_supply": 1000000000.0,
  "holder_count": 930940,
  "watchlist_count": 1451276,
  "date_added": "2017-09-20T00:00:00.000Z",
  "date_launched": "2017-09-08T00:00:00.000Z",
  "last_updated": "2026-12-15T13:21:12.133Z",
  "tags": [
    "Platform",
    "Cosmos Ecosystem",
    "DeFi",
    "Privacy",
    "Interoperability"
  ],
  "links": {
    "website": [
      "https://chain.link/"
    ],
    "technical_doc": [
      "https://chain.link/whitepaper"
    ],
    "explorer": [
      "https://etherscan.io/token/0x514910771af9ca656af840dff83e8264ecf986ca",
      "https://bscscan.com/token/0xf8a0bf9cf54bb92f17374d9e9a321e6a111a51bd",
      "https://solscan.io/token/LinkhB3afbBKb2EQQu7s7umdZceV3wcvAUJhQAfQ23L"
    ],
    "source_code": [
      "https://github.com/smartcontractkit/chainlink"
    ],
    "message_board": [
      "https://blog.chain.link/"
    ],
    "chat": [
      "https://t.me/chainlinkofficial"
    ],
    "announcement": [
      "https://blog.chain.link/"
    ],
    "reddit": [
      "https://reddit.com/r/chainlink"
    ],
    "facebook": [
      "https://www.facebook.com/chainlink.smartcontract"
    ],
    "twitter": [
      "https://twitter.com/Chainlink"
    ]
  },
  "platforms": [
    {
      "platform": "Ethereum",
      "contract_address": "0x514910771af9ca656af840dff83e8264ecf986ca",
      "explorer_url": "https://etherscan.io/token/0x514910771af9ca656af840dff83e8264ecf986ca"
    },
    {
      "platform": "BNB Smart Chain (BEP20)",
      "contract_address": "0xf8a0bf9cf54bb92f17374d9e9a321e6a111a51bd",
      "explorer_url": "https://bscscan.com/token/0xf8a0bf9cf54bb92f17374d9e9a321e6a111a51bd"
    },
    {
      "platform": "Solana",
      "contract_address": "LinkhB3afbBKb2EQQu7s7umdZceV3wcvAUJhQAfQ23L",
      "explorer_url": "https://solscan.io/token/LinkhB3afbBKb2EQQu7s7umdZceV3wcvAUJhQAfQ23L"
    }
  ],
  "related_coins": [
    {
      "name": "Uniswap",
      "slug": "uniswap",
      "url": "https://coinmarketcap.com/currencies/uniswap/",
      "price": 3.908902171194401,
      "percent_change_24h": -2.181317251459
    },
    {
      "name": "Oasis",
      "slug": "oasis-network",
      "url": "https://coinmarketcap.com/currencies/oasis-network/",
      "price": 0.0033694727009295987,
      "percent_change_24h": -5.057741247693
    },
    {
      "name": "Band",
      "slug": "band-protocol",
      "url": "https://coinmarketcap.com/currencies/band-protocol/",
      "price": 0.11565658018642412,
      "percent_change_24h": -3.86220968237
    }
  ],
  "description": "What Is Chainlink (LINK)?\n\nFounded in 2017, Chainlink is the standard for onchain finance, enabling high-quality data, secure cross-chain interoperability, and compliant connectivity across global markets. Chainlink powers leading tokenized assets, financial institutions, market infrastructures, and decentralized applications by providing secure access to real-world data, cross-chain messaging…",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "CoinMarketCap Coin Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### CoinMarketCap Coin Listings

Get CoinMarketCap's ranked cryptocurrency list with each coin's price, market cap, 24h volume, supply and 1h/24h/7d/30d/1y price changes in your chosen currency.

- Endpoint: `POST https://api.dataguru.cc/api/v1/coinmarketcap/coins/listings`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/coinmarketcap-coin-listings/
- Documentation: https://dataguru.cc/documentation/coinmarketcap-coin-listings/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `currency` | string | no | Fiat currency code to quote prices in, e.g. USD, EUR, GBP (default USD). Allowed: `USD`, `EUR`, `GBP`, `JPY`, `CAD`, `AUD`, `CHF`, `CNY`, `INR`, `KRW`, `BRL`, `RUB`, `TRY`, `HKD`, `SGD`, `MXN`, `SEK`, `NOK`, `DKK`, `PLN`, `ZAR`, `NZD`, `IDR`, `THB`, `PHP`, `MYR`, `VND`, `AED`, `SAR`, `ILS`, `ARS`, `CLP`, `CZK`, `HUF`, `NGN`, `PKR`, `UAH`, `TWD`, `COP`, `EGP`, `KZT`, `BDT`. |
| `limit` | integer | no | Number of coins to return, starting from the top (1-500). Default: `100`. |
| `sort` | string | no | Rank coins by this field, highest first. Default: `market_cap`. Allowed: `market_cap`, `volume_24h`, `price`, `percent_change_24h`, `percent_change_7d`. |

**Response fields:** `currency`, `sort`, `total_coins`, `returned_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/coinmarketcap/coins/listings" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "currency": "USD",
  "sort": "market_cap",
  "total_coins": 7685,
  "returned_results": 100,
  "results": [
    {
      "rank": 1,
      "id": 1,
      "name": "Bitcoin",
      "symbol": "BTC",
      "slug": "bitcoin",
      "url": "https://coinmarketcap.com/currencies/bitcoin/",
      "logo": "https://s2.coinmarketcap.com/static/img/coins/64x64/1.png",
      "currency": "USD",
      "price": 45899.29007045168,
      "market_cap": 923490273770.7325,
      "fully_diluted_market_cap": 963885091479.49,
      "volume_24h": 32152925352.97789,
      "market_cap_dominance": 55.049,
      "percent_change_1h": 1.020872021016,
      "percent_change_24h": -1.806853928173,
      "percent_change_7d": -3.507630498389,
      "percent_change_30d": -29.934840269329,
      "percent_change_1y": -48.807824778529,
      "circulating_supply": 20119925.0,
      "total_supply": 20119925.0,
      "max_supply": 21000000.0,
      "market_pair_count": 12815,
      "date_added": "2010-07-13T00:00:00.000Z",
      "last_updated": "2026-12-15T13:04:57.031Z",
      "tags": [
        "mineable",
        "pow",
        "sha-256",
        "store-of-value",
        "state-channel"
      ]
    },
    {
      "rank": 10,
      "id": 1437,
      "name": "Zcash",
      "symbol": "ZEC",
      "slug": "zcash",
      "url": "https://coinmarketcap.com/currencies/zcash/",
      "logo": "https://s2.coinmarketcap.com/static/img/coins/64x64/1437.png",
      "currency": "USD",
      "price": 632.6174366307818,
      "market_cap": 10763398575.980124,
      "fully_diluted_market_cap": 13284966169.25,
      "volume_24h": 826236819.7495775,
      "market_cap_dominance": 0.6416,
      "percent_change_1h": 0.748963917843,
      "percent_change_24h": -10.262492296547,
      "percent_change_7d": -16.357267513556,
      "percent_change_30d": -31.232476888071,
      "percent_change_1y": 54.083425028148,
      "circulating_supply": 17014071.93785907,
      "total_supply": 17014071.93785907,
      "max_supply": 21000000.0,
      "market_pair_count": 711,
      "date_added": "2016-10-29T00:00:00.000Z",
      "last_updated": "2026-12-15T13:04:57.133Z",
      "tags": [
        "mineable",
        "pow",
        "equihash",
        "medium-of-exchange",
        "privacy"
      ]
    },
    {
      "rank": 14,
      "id": 1975,
      "name": "Chainlink",
      "symbol": "LINK",
      "slug": "chainlink",
      "url": "https://coinmarketcap.com/currencies/chainlink/",
      "logo": "https://s2.coinmarketcap.com/static/img/coins/64x64/1975.png",
      "currency": "USD",
      "price": 6.981049096729554,
      "market_cap": 5353417293.361721,
      "fully_diluted_market_cap": 6981049096.73,
      "volume_24h": 242712264.24334064,
      "market_cap_dominance": 0.3191,
      "percent_change_1h": 0.938685880677,
      "percent_change_24h": -2.80059943487,
      "percent_change_7d": -6.941204532039,
      "percent_change_30d": -25.136602714094,
      "percent_change_1y": -48.929127507183,
      "circulating_supply": 766849970.424884,
      "total_supply": 1000000000.0,
      "max_supply": 1000000000.0,
      "market_pair_count": 2326,
      "date_added": "2017-09-20T00:00:00.000Z",
      "last_updated": "2026-12-15T13:04:57.066Z",
      "tags": [
        "platform",
        "cosmos-ecosystem",
        "defi",
        "privacy",
        "interoperability"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "CoinMarketCap Coin Listings",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
