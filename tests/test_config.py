from src.config import BENCHMARK, NAMES


def test_two_instruments_and_one_benchmark():
    instruments = [ticker for ticker in NAMES if ticker != BENCHMARK]
    assert len(instruments) == 2
    assert BENCHMARK in NAMES
    assert "AAPL" not in NAMES
