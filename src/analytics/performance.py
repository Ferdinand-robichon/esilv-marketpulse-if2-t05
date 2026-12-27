"""Calculs de performance sur un tableau de prix (une colonne par ticker)."""


def check_prices(prices):
    if prices.empty:
        raise ValueError("Le tableau de prix est vide.")


def total_return(prices):
    """Rendement de chaque série sur la période, en %."""
    check_prices(prices)
    return (prices.iloc[-1] / prices.iloc[0] - 1) * 100


def base_100(prices):
    """Ramène chaque série à 100 au premier jour."""
    check_prices(prices)
    return prices / prices.iloc[0] * 100
