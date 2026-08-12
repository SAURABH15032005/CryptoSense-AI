import requests
from datetime import datetime


def get_live_bitcoin_price():
    try:
        url = "https://api.coingecko.com/api/v3/simple/price"

        params = {
            "ids": "bitcoin",
            "vs_currencies": "usd",
            "include_24hr_change": "true"
        }

        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        return {
            "price": data["bitcoin"]["usd"],
            "change_24h": round(data["bitcoin"]["usd_24h_change"], 2)
        }

    except Exception as e:
        return {
            "price": None,
            "change_24h": None,
            "error": str(e)
        }


def get_bitcoin_history(days=30):
    try:
        url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"

        params = {
            "vs_currency": "usd",
            "days": days
        }

        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        prices = data["prices"]

        labels = []
        values = []

        for entry in prices:
            timestamp = entry[0]
            price = entry[1]

            date_str = datetime.fromtimestamp(
                timestamp / 1000
            ).strftime("%d %b")

            labels.append(date_str)
            values.append(round(price, 2))

        return {
            "labels": labels,
            "values": values
        }

    except Exception as e:
        return {
            "labels": [],
            "values": [],
            "error": str(e)
        }