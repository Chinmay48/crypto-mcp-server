from src.server import mcp

if __name__ == "__main__":
    import sys
    print("🚀 Crypto MCP Server starting...", file=sys.stderr)
    mcp.run()