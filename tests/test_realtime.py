import pytest
from src.exchanges.ccxt_wrapper import get_realtime_price

def test_realtime_price_success():
    data=get_realtime_price("binance","BTC/USDT")
    assert "price" in data
    assert "bid" in data
    assert "ask" in data
    assert "timestamp" in data
    assert data["symbol"] == "BTC/USDT"
    assert data["exchange"] == "binance"
    
def test_invalid_exchange():
    with pytest.raises(ValueError):
        get_realtime_price("invalidexchange123", "BTC/USDT")
        
def test_invalid_symbol():
    with pytest.raises(RuntimeError):
        get_realtime_price("binance", "INVALID/PAIR")

    