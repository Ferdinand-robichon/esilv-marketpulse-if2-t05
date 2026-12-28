"""Calculs de performance sur un tableau de prix (une colonne par ticker)."""

from src.config import BENCHMARK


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


def relative_performance(prices):
    """Rendement de chaque action moins celui de l'indice, en points."""
    if BENCHMARK not in prices.columns:
        raise ValueError("L'indice est absent du tableau de prix.")
    returns = total_return(prices)
    return returns.drop(BENCHMARK) - returns[BENCHMARK]
