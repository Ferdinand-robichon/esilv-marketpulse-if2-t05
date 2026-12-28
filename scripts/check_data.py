"""Vérifie que Yahoo Finance répond : python -m scripts.check_data"""

from src.data.yahoo import load_prices

if __name__ == "__main__":
    prices = load_prices()
    print(f"{len(prices)} dates, du {prices.index[0].date()} au {prices.index[-1].date()}")
    print(prices.tail(3).round(2).to_string())
