import sys
import traceback
import logging

# Set up logging to a file
logging.basicConfig(
    level=logging.DEBUG,
    filename='C:/Users/chinm/mcp_server_debug.log',
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logging.info("=== Server Starting ===")
logging.info(f"Python version: {sys.version}")
logging.info(f"Working directory: {sys.path}")

try:
    logging.info("Attempting to import mcp...")
    from src.server import mcp
    logging.info("Import successful!")
    
    logging.info("Starting MCP server...")
    mcp.run()
    
except Exception as e:
    logging.error(f"Error occurred: {str(e)}")
    logging.error(traceback.format_exc())
    raise