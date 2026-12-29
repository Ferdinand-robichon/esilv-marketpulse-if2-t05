import pandas as pd
import pytest

from src.analytics.performance import base_100, relative_performance, total_return


@pytest.fixture
def prices():
    return pd.DataFrame(
        {
            "V": [200.0, 210.0, 220.0],
            "MA": [400.0, 380.0, 360.0],
            "^GSPC": [5000.0, 5000.0, 5250.0],
        },
        index=pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07"]),
    )


# Calcul à la main : 220/200 = +10 %, 360/400 = -10 %, 5250/5000 = +5 %
def test_total_return_matches_hand_calculation(prices):
    result = total_return(prices)
    assert result["V"] == pytest.approx(10)
    assert result["MA"] == pytest.approx(-10)
    assert result["^GSPC"] == pytest.approx(5)


def test_total_return_is_zero_with_one_date(prices):
    assert total_return(prices.head(1)).tolist() == [0, 0, 0]


def test_base_100_starts_at_100(prices):
    assert base_100(prices).iloc[0].tolist() == [100, 100, 100]


def test_base_100_matches_total_return(prices):
    last = base_100(prices).iloc[-1] - 100
    assert last.tolist() == pytest.approx(total_return(prices).tolist())


def test_empty_prices_raise_an_error(prices):
    with pytest.raises(ValueError):
        total_return(prices.head(0))
    with pytest.raises(ValueError):
        base_100(prices.head(0))


# Calcul à la main : Visa 10 - 5 = +5 points, Mastercard -10 - 5 = -15 points
def test_relative_performance_matches_hand_calculation(prices):
    result = relative_performance(prices)
    assert list(result.index) == ["V", "MA"]
    assert result["V"] == pytest.approx(5)
    assert result["MA"] == pytest.approx(-15)


def test_relative_performance_needs_the_benchmark(prices):
    with pytest.raises(ValueError, match="indice"):
        relative_performance(prices.drop(columns="^GSPC"))
