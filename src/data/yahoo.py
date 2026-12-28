"""Récupération et nettoyage des prix Yahoo Finance."""

import pandas as pd
import yfinance as yf

from src.config import NAMES, PERIOD


class DataError(Exception):
    """Les données sont absentes ou inutilisables."""


def fetch_closes(ticker, period=PERIOD):
    """Télécharge les clôtures journalières d'un ticker, sans ajustement des dividendes."""
    try:
        history = yf.Ticker(ticker).history(period=period, interval="1d", auto_adjust=False)
    except Exception as error:
        raise DataError(f"Yahoo Finance ne répond pas pour {ticker}.") from error
    if history.empty:
        raise DataError(f"Aucune donnée reçue pour {ticker}.")
    return history["Close"]


def clean_closes(closes):
    """Garde une clôture valide par jour, dans l'ordre des dates."""
    closes = closes.dropna().copy()
    # On retire le fuseau horaire pour garder seulement la date de bourse
    closes.index = pd.DatetimeIndex(closes.index).tz_localize(None).normalize()
    closes = closes[~closes.index.duplicated(keep="last")]
    if (closes <= 0).any():
        raise DataError("Une clôture est négative ou nulle.")
    return closes.sort_index()


def align_closes(series_by_ticker):
    """Réunit les séries en gardant seulement les dates communes."""
    prices = pd.concat(series_by_ticker, axis=1, join="inner").sort_index()
    if len(prices) < 2:
        raise DataError("Il faut au moins deux dates communes pour comparer les séries.")
    return prices


def load_prices(fetch=fetch_closes):
    """Renvoie un tableau de prix : une ligne par date, une colonne par ticker."""
    return align_closes({ticker: clean_closes(fetch(ticker)) for ticker in NAMES})
