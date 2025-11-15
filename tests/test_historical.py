import pytest
from src.exchanges.ccxt_wrapper import get_historical_data

def test_historical_data_success():
    ohlcv = get_historical_data(
        exchange="binance",
        symbol="BTC/USDT",
        timeframe="1h",
        limit=5
    )

 
    assert isinstance(ohlcv, list)
    assert len(ohlcv) == 5

 
    first_row = ohlcv[0]
    assert len(first_row) == 6

def test_invalid_exchange():
    with pytest.raises(ValueError):
        get_historical_data(
            exchange="invalidexchange123",
            symbol="BTC/USDT",
            timeframe="1h",
            limit=5
        )


def test_invalid_symbol():
    with pytest.raises(RuntimeError):
        get_historical_data(
            exchange="binance",
            symbol="INVALID/PAIR",
            timeframe="1h",
            limit=5
        )


def test_invalid_timeframe():
    with pytest.raises(RuntimeError):
        get_historical_data(
            exchange="binance",
            symbol="BTC/USDT",
            timeframe="9999m",  
            limit=5
        )
