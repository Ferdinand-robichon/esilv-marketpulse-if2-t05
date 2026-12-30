"""Choix de la période sur un tableau de prix."""

import pandas as pd


def select_period(prices, months):
    """Garde les derniers mois, comptés depuis la dernière date disponible."""
    start = prices.index[-1] - pd.DateOffset(months=months)
    return prices[prices.index >= start]
