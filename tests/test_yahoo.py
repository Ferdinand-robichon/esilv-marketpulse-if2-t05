import pandas as pd
import pytest

from src.config import NAMES
from src.data import yahoo
from src.data.yahoo import DataError, align_closes, clean_closes, load_prices


def make_closes(values, dates, tz=None):
    return pd.Series(values, index=pd.DatetimeIndex(dates, tz=tz), dtype=float)


def test_clean_closes_sorts_and_removes_missing_values():
    raw = make_closes(
        [12, None, 10], ["2026-01-07", "2026-01-06", "2026-01-05"], "America/New_York"
    )
    result = clean_closes(raw)
    assert result.tolist() == [10, 12]
    assert result.index.tolist() == [pd.Timestamp("2026-01-05"), pd.Timestamp("2026-01-07")]


def test_clean_closes_rejects_zero_price():
    with pytest.raises(DataError):
        clean_closes(make_closes([10, 0], ["2026-01-05", "2026-01-06"]))


def test_align_closes_keeps_only_common_dates():
    result = align_closes(
        {
            "V": make_closes([1, 2, 3], ["2026-01-05", "2026-01-06", "2026-01-07"]),
            "MA": make_closes([4, 5], ["2026-01-05", "2026-01-07"]),
            "^GSPC": make_closes([6, 7, 8], ["2026-01-05", "2026-01-07", "2026-01-08"]),
        }
    )
    assert [str(day.date()) for day in result.index] == ["2026-01-05", "2026-01-07"]
    assert result["V"].tolist() == [1, 3]


def test_align_closes_needs_two_common_dates():
    with pytest.raises(DataError):
        align_closes(
            {
                "V": make_closes([1, 2], ["2026-01-05", "2026-01-06"]),
                "MA": make_closes([3, 4], ["2026-01-06", "2026-01-07"]),
            }
        )


def test_load_prices_returns_the_three_series():
    prices = load_prices(fetch=lambda ticker: make_closes([10, 11], ["2026-01-05", "2026-01-06"]))
    assert list(prices.columns) == list(NAMES)


def test_fetch_closes_reports_empty_answer(monkeypatch):
    class EmptyTicker:
        def __init__(self, ticker):
            pass

        def history(self, **options):
            return pd.DataFrame()

    monkeypatch.setattr(yahoo.yf, "Ticker", EmptyTicker)
    with pytest.raises(DataError):
        yahoo.fetch_closes("V")
