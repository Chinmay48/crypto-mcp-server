import ccxt
from cachetools import TTLCache

price_cache=TTLCache(maxsize=500,ttl=10)
market_cache=TTLCache(maxsize=100,ttl=3600)


def get_exchange(exchange_name:str):
    try:
        exchange_name=exchange_name.lower()
        if not hasattr(ccxt,exchange_name):
            raise ValueError(f"Exchange {exchange_name} is not supported")
        return getattr(ccxt,exchange_name)()
    except Exception:
        raise ValueError(f"Invalid exchange: {exchange_name}")

def get_realtime_price(exchange:str,symbol:str):
    cache_key=f"{exchange}:{symbol}"
    if cache_key in price_cache:
        return price_cache[cache_key]
    ex=get_exchange(exchange)
    
    try:
        ticker=ex.fetch_ticker(symbol)
        data = {
            "exchange": exchange,
            "symbol": symbol,
            "price": ticker.get("last"),
            "bid": ticker.get("bid"),
            "ask": ticker.get("ask"),
            "timestamp": ticker.get("timestamp"),
        }
        price_cache[cache_key] = data
        return data
    except Exception as e:
        raise RuntimeError(f"Failed to fetch realtime price: {str(e)}")
    
    
def get_historical_data(exchange: str, symbol: str, timeframe: str, limit: int):
    ex = get_exchange(exchange)

    try:
        ohlcv = ex.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
        return ohlcv

    except Exception as e:
        raise RuntimeError(f"Failed to fetch historical data: {str(e)}")


def get_supported_markets(exchange: str):
    exchange = exchange.lower()

    
    if exchange in market_cache:
        return market_cache[exchange]

    ex = get_exchange(exchange)

    try:
        markets = ex.load_markets()
        market_list = list(markets.keys())

        market_cache[exchange] = market_list
        return market_list

    except Exception as e:
        raise RuntimeError(f"Failed to load markets: {str(e)}")