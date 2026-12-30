"""Tickers et période du projet."""

BENCHMARK = "^GSPC"

# Ticker Yahoo Finance -> nom affiché
NAMES = {
    "V": "Visa",
    "MA": "Mastercard",
    BENCHMARK: "S&P 500",
}

PERIOD = "1y"

# Nombre de mois -> texte affiché dans le dashboard
PERIOD_CHOICES = {
    1: "1 mois",
    3: "3 mois",
    6: "6 mois",
    12: "1 an",
}
DEFAULT_MONTHS = 12
