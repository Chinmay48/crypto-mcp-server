from mcp.server.fastmcp import FastMCP
from src.exchanges.ccxt_wrapper import (
    get_realtime_price,
    get_historical_data,
    get_supported_markets
)

from src.schemas.market import (
    PriceResponse,
    HistoryResponse,
    ErrorResponse
)


mcp=FastMCP("CryptoMCPServer")

@mcp.tool()
def realtime_price(exchange:str,symbol:str)->PriceResponse:
     """
    Fetch real-time market price for a crypto symbol from a given exchange.
    Example: exchange="binance", symbol="BTC/USDT"
    """
     try:
        data=get_realtime_price(exchange,symbol)
        return PriceResponse(**data)
     except Exception as e:
        return ErrorResponse(error=str(e))

@mcp.tool()
def historical_data(
    exchange:str,symbol:str,timeframe:str='1h',limit:int=100
)-> HistoryResponse:
    """
    Fetch historical OHLCV data.
    timeframe options: 1m, 5m, 15m, 1h, 4h, 1d, 1w
    """
    try:
         ohlcv = get_historical_data(exchange, symbol, timeframe, limit)
         return HistoryResponse(
            exchange=exchange,
            symbol=symbol,
            timeframe=timeframe,
            limit=limit,
            ohlcv=ohlcv
        )
    except Exception as e:
        return ErrorResponse(error=str(e))
         
        
        
@mcp.tool()
def supported_markets(exchange:str):
    """
    Returns a list of available markets from an exchange.
    Example: exchange="binance"
    """
    try:
        return get_supported_markets(exchange)
    except Exception as e:
        return {"error":str(e)}
    
@mcp.tool()
def health_check():
    """Simple health check."""
    return {"status": "ok", "server": "CryptoMCPServer"}

if __name__ == "__main__":
    print("🚀 Crypto MCP Server running...")
    mcp.run()
    

    