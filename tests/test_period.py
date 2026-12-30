import pandas as pd
import pytest

from src.analytics.performance import base_100
from src.analytics.period import select_period


@pytest.fixture
def prices():
    # Un an de jours de semaine, du lundi 29/12/2025 au mardi 29/12/2026
    dates = pd.bdate_range("2025-12-29", "2026-12-29")
    return pd.DataFrame({"V": range(100, 100 + len(dates))}, index=dates)


# Le 29/11/2026 est un dimanche : la période commence le lundi 30/11
@pytest.mark.parametrize(
    "months, first_day",
    [(1, "2026-11-30"), (3, "2026-09-29"), (6, "2026-06-29"), (12, "2025-12-29")],
)
def test_select_period_starts_on_the_right_day(prices, months, first_day):
    result = select_period(prices, months)
    assert result.index[0] == pd.Timestamp(first_day)
    assert result.index[-1] == prices.index[-1]


def test_base_100_restarts_on_the_first_day_of_the_period(prices):
    assert base_100(select_period(prices, 3)).iloc[0].tolist() == [100]
