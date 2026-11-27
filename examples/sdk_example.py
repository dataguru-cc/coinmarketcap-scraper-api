"""CoinMarketCap scraper API: DataGuru Python SDK example.

Runs DataGuru's CoinMarketCap APIs and prints the JSON they return:
  - CoinMarketCap Coin Details: $0.0022 per successful request ($2.20 per 1,000)
  - CoinMarketCap Coin Listings: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py coinmarketcap-coin-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def coinmarketcap_coin_details(dg):
    """CoinMarketCap Coin Details: Get a cryptocurrency's details from its CoinMarketCap page, including USD price, rank, market cap, volume, price changes, 24h/52-week/all-time highs and lows, supply, contract addresses, links, tags and description."""
    return dg.call(
        "coinmarketcap-coin-details",
        coin_url="https://coinmarketcap.com/currencies/bitcoin/",
    )


def coinmarketcap_coin_listings(dg):
    """CoinMarketCap Coin Listings: Get CoinMarketCap's ranked cryptocurrency list with each coin's price, market cap, 24h volume, supply and 1h/24h/7d/30d/1y price changes in your chosen currency."""
    return dg.call("coinmarketcap-coin-listings")


EXAMPLES = {
    "coinmarketcap-coin-details": coinmarketcap_coin_details,
    "coinmarketcap-coin-listings": coinmarketcap_coin_listings,
}
DEFAULT = ['coinmarketcap-coin-details', 'coinmarketcap-coin-listings']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
