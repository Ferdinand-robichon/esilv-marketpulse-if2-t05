"""Dashboard Dash : python -m src.app.dashboard"""

from io import StringIO

import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output, State, dcc, html

from src.analytics.performance import base_100, relative_performance, total_return
from src.analytics.period import select_period
from src.config import BENCHMARK, DEFAULT_MONTHS, NAMES, PERIOD_CHOICES
from src.data.yahoo import DataError, load_prices

COLORS = {"V": "#1f5fbf", "MA": "#d9660a", BENCHMARK: "#6b7280"}

PAGE = {"fontFamily": "Arial, sans-serif", "maxWidth": "1000px", "margin": "30px auto"}
CARDS = {"display": "flex", "gap": "16px", "flexWrap": "wrap", "padding": "0 16px"}
CARD = {"flex": "1", "minWidth": "180px", "padding": "12px 16px", "border": "1px solid #d1d5db"}


def format_percent(value):
    return f"{value:+.2f} %".replace(".", ",")


def format_points(value):
    return f"{value:+.2f} points".replace(".", ",")


def build_figure(prices):
    """Graphique des trois séries en base 100."""
    indexed = base_100(prices)
    figure = go.Figure()
    for ticker in indexed.columns:
        figure.add_scatter(
            x=indexed.index,
            y=indexed[ticker],
            name=NAMES[ticker],
            mode="lines",
            line={"color": COLORS[ticker], "width": 2},
            hovertemplate="%{y:.1f}",
        )
    figure.update_layout(
        template="plotly_white",
        hovermode="x unified",
        yaxis_title="Base 100 au premier jour",
        xaxis_hoverformat="%d/%m/%Y",
        xaxis_tickformat="%d/%m/%y",
        legend={"orientation": "h", "y": 1.1},
        margin={"l": 60, "r": 20, "t": 40, "b": 40},
    )
    return figure


def build_cards(prices):
    """Une carte par série avec son rendement."""
    returns = total_return(prices)
    return [
        html.Div(
            [
                html.Div(NAMES[ticker], style={"color": COLORS[ticker], "fontWeight": "bold"}),
                html.Div(format_percent(returns[ticker]), style={"fontSize": "28px"}),
                html.Div("Rendement sur la période", style={"color": "#4b5563"}),
            ],
            style=CARD,
        )
        for ticker in prices.columns
    ]


def build_relative_cards(prices):
    """Une carte par action avec son écart à l'indice."""
    gaps = relative_performance(prices)
    return [
        html.Div(
            [
                html.Div(NAMES[ticker], style={"color": COLORS[ticker], "fontWeight": "bold"}),
                html.Div(format_points(gaps[ticker]), style={"fontSize": "28px"}),
                html.Div(f"Écart avec le {NAMES[BENCHMARK]}", style={"color": "#4b5563"}),
            ],
            style=CARD,
        )
        for ticker in gaps.index
    ]


def build_details(prices):
    """Dates affichées et source des données."""
    start, end = prices.index[0], prices.index[-1]
    return (
        f"Du {start:%d/%m/%Y} au {end:%d/%m/%Y}, {len(prices)} jours de bourse. "
        "Clôtures journalières en dollars, hors dividendes. Source : Yahoo Finance."
    )


def update_period(months, stored_prices):
    """Recalcule la page pour la période choisie, sans rappeler Yahoo Finance."""
    prices = select_period(pd.read_json(StringIO(stored_prices), orient="split"), months)
    return (
        build_details(prices),
        build_cards(prices),
        build_relative_cards(prices),
        build_figure(prices),
    )


def build_page(load=load_prices):
    """Contenu de la page, ou un message si les données manquent."""
    title = html.H1("Visa et Mastercard face au S&P 500", style={"padding": "0 16px"})
    try:
        prices = load()
    except DataError as error:
        message = f"Données indisponibles. {error} Rechargez la page dans quelques minutes."
        return html.Div(
            [title, html.P(message, id="error", style={"padding": "0 16px"})], style=PAGE
        )

    stored_prices = prices.to_json(orient="split", date_format="iso")
    selected = select_period(prices, DEFAULT_MONTHS)
    return html.Div(
        [
            title,
            dcc.Store(id="prices", data=stored_prices),
            dcc.RadioItems(
                id="period",
                options=[
                    {"label": text, "value": months} for months, text in PERIOD_CHOICES.items()
                ],
                value=DEFAULT_MONTHS,
                inline=True,
                style={"padding": "0 16px"},
                labelStyle={"marginRight": "16px"},
            ),
            html.P(build_details(selected), id="details", style={"padding": "0 16px"}),
            html.Div(build_cards(selected), id="cards", style=CARDS),
            html.Div(
                build_relative_cards(selected),
                id="relative-cards",
                style={**CARDS, "marginTop": "16px"},
            ),
            dcc.Graph(id="chart", figure=build_figure(selected)),
        ],
        style=PAGE,
    )


def create_app(load=load_prices):
    # Si Yahoo ne répond pas, la page n'a pas les éléments du callback : ce n'est pas une erreur
    app = Dash(__name__, title="MarketPulse", suppress_callback_exceptions=True)
    # Une fonction : les données sont relues à chaque chargement de la page
    app.layout = lambda: build_page(load)
    app.callback(
        Output("details", "children"),
        Output("cards", "children"),
        Output("relative-cards", "children"),
        Output("chart", "figure"),
        Input("period", "value"),
        State("prices", "data"),
        prevent_initial_call=True,
    )(update_period)
    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=8050)
