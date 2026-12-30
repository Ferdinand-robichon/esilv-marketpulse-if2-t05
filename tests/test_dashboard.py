import pandas as pd
import pytest

from src.app.dashboard import (
    build_cards,
    build_figure,
    build_page,
    build_relative_cards,
    create_app,
    format_percent,
    update_period,
)
from src.config import NAMES
from src.data.yahoo import DataError


@pytest.fixture
def prices():
    return pd.DataFrame(
        {"V": [200.0, 220.0], "MA": [400.0, 360.0], "^GSPC": [5000.0, 5250.0]},
        index=pd.to_datetime(["2026-01-05", "2026-01-06"]),
    )


def test_figure_shows_three_series_from_100(prices):
    figure = build_figure(prices)
    assert [trace.name for trace in figure.data] == list(NAMES.values())
    assert [trace.y[0] for trace in figure.data] == [100, 100, 100]


def test_cards_show_returns(prices):
    values = [card.children[1].children for card in build_cards(prices)]
    assert values == ["+10,00 %", "-10,00 %", "+5,00 %"]


def test_relative_cards_show_gap_with_benchmark(prices):
    values = [card.children[1].children for card in build_relative_cards(prices)]
    assert values == ["+5,00 points", "-15,00 points"]


def test_page_contains_the_relative_cards(prices):
    page = build_page(lambda: prices)
    assert "relative-cards" in [getattr(child, "id", None) for child in page.children]


def test_format_percent_uses_a_sign_and_a_comma():
    assert format_percent(1.234) == "+1,23 %"


def test_page_shows_a_message_when_data_is_missing():
    def broken_load():
        raise DataError("Aucune donnée reçue pour V.")

    page = build_page(broken_load)
    assert page.children[1].id == "error"
    assert "Aucune donnée reçue pour V." in page.children[1].children


def test_app_serves_the_page(prices):
    client = create_app(lambda: prices).server.test_client()
    assert client.get("/").status_code == 200
    layout = client.get("/_dash-layout")
    assert layout.status_code == 200
    assert "Mastercard" in layout.get_data(as_text=True)


def test_update_period_recalculates_everything():
    prices = pd.DataFrame(
        {"V": [100.0, 200.0, 220.0], "MA": [100.0, 400.0, 360.0], "^GSPC": [100.0, 5000.0, 5250.0]},
        index=pd.to_datetime(["2026-01-05", "2026-06-05", "2026-06-15"]),
    )
    stored_prices = prices.to_json(orient="split", date_format="iso")
    details, cards, relative_cards, figure = update_period(1, stored_prices)
    assert details.startswith("Du 05/06/2026 au 15/06/2026, 2 jours de bourse.")
    assert [card.children[1].children for card in cards] == ["+10,00 %", "-10,00 %", "+5,00 %"]
    assert [card.children[1].children for card in relative_cards] == [
        "+5,00 points",
        "-15,00 points",
    ]
    assert [trace.y[0] for trace in figure.data] == [100, 100, 100]
