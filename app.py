from flask import Flask, render_template
import requests

app = Flask(__name__)

API_URL = "https://api.coingecko.com/api/v3/coins/markets"
GLOBAL_URL = "https://api.coingecko.com/api/v3/global"

@app.route("/")
def dashboard():

    # ---------- Fetch global data ----------
    global_resp = requests.get(GLOBAL_URL).json()
    if "data" not in global_resp:
        return "CoinGecko API limit reached. Try again in a few minutes."

    global_data = global_resp["data"]
    market_cap = global_data["total_market_cap"]["usd"]
    volume_24h = global_data["total_volume"]["usd"]
    market_cap_change = global_data["market_cap_change_percentage_24h_usd"]

    # ---------- Fetch coins ----------
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 10,
        "page": 1,
        "sparkline": False
    }

    coins = requests.get(API_URL, params=params).json()

    # If coins returns error (string)
    if isinstance(coins, dict) and "error" in coins:
        return f"CoinGecko Error: {coins['error']}"

    # If coins is not a list → error
    if not isinstance(coins, list):
        return "Unexpected API response format."

    return render_template(
        "dashboard.html",
        market_cap=market_cap,
        volume_24h=volume_24h,
        market_cap_change=market_cap_change,
        coins=coins
    )


if __name__ == "__main__":
    app.run(debug=True)
