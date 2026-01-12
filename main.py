import sys
from server import mcp

# Import tools so they get registered via decorators
import tools.scraping_tools

# Entry point to run the server
if __name__ == "__main__":
    try:
        print("Starting MCP server...", file=sys.stderr)
        mcp.run()
    except Exception as e:
        print(f"Error starting server: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc(file=sys.stderr)
        raise