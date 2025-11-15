from pydantic import BaseModel
from typing import List,Optional,Any

class OHLCV(BaseModel):
    timestamp:Any
    open:Optional[float]
    high:Optional[float]
    low:Optional[float]
    close:Optional[float]
    volume:Optional[float]

class PriceResponse(BaseModel):
    exchange: str
    symbol: str
    price: Optional[float]
    bid: Optional[float]
    ask: Optional[float]
    timestamp: Optional[int]
    
class HistoryResponse(BaseModel):
    exchange: str
    symbol: str
    timeframe: str
    limit: int
    ohlcv: List[List[Any]]
    
class ErrorResponse(BaseModel):
    error: str