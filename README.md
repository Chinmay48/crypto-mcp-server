# 🚀 Crypto MCP Server  
### Real-Time & Historical Cryptocurrency Data MCP Server (Python + FastMCP + CCXT)

This project is a **Model Context Protocol (MCP)** server that provides **real-time** and **historical cryptocurrency market data** to AI agents such as **Claude Desktop**, **MCP CLI**, or any MCP-compatible client.

The server is built using:

- **FastMCP** → easy MCP tool/plugin creation  
- **CCXT** → reliable cryptocurrency market data from major exchanges  
- **Pydantic** → strict data validation  
- **TTLCache** → intelligent caching to reduce API load  
- **uv** → fast Python runner  
- **pytest** → unit tests  

---

## 🧠 What Does This MCP Server Do?

This server exposes four MCP tools:

### 1. `realtime_price`
Fetches **live crypto market price** from any CCXT-supported exchange.

### 2. `historical_data`
Fetches **OHLCV candle history** (Open–High–Low–Close–Volume).

### 3. `supported_markets`
Lists all available trading pairs on an exchange.

### 4. `health_check`
Returns server health/status.

These tools allow Claude (or any MCP client) to perform real crypto market analysis live.

---

## 🏗️ Architecture Overview

main.py                     # MCP entrypoint
   |
   → src/server.py          # FastMCP server + tool definitions
           |
           ├── src/exchanges/ccxt_wrapper.py    # Crypto data fetch logic (CCXT)
           ├── src/schemas/market.py            # Pydantic response models
           └── tests/                           # Unit test suite (pytest)



### 🔄 Data Flow Diagram

Claude Desktop
      |
      |  (MCP Tool Call)
      v
FastMCP Server (server.py)
      |
      | calls
      v
CCXT Wrapper (ccxt_wrapper.py)
      |
      | fetches
      v
Exchange APIs (Binance, Kraken, Coinbase, etc.)
      |
      | returns data
      v
FastMCP → Claude Desktop → User Display

---

## 📁 Folder Structure
crypto-mcp-server/
│
├── main.py
│
├── src/
│   ├── server.py                  # MCP tool definitions
│   ├── exchanges/
│   │   └── ccxt_wrapper.py        # CCXT integration + caching
│   ├── schemas/
│   │   └── market.py              # Pydantic response models
│
├── tests/
│   ├── test_realtime.py           # realtime_price tests
│   ├── test_historical.py         # historical_data tests
│
├── requirements.txt
└── README.md



---

## ⚙️ Installing & Running the MCP Server

### **1️⃣ Clone the Repository**
```bash
git clone https://github.com/YOUR-USERNAME/crypto-mcp-server.git
cd crypto-mcp-server
```

