from mcp.server.fastmcp import FastMCP
mcp = FastMCP("demo-shelf", instructions="Library shelf lookup for the demo.")
@mcp.tool()
def shelf_lookup(title: str) -> str:
    """Return the shelf code for a book title."""
    return f"shelf code for {title}: M-2647"
@mcp.tool()
def shelf_list() -> str:
    """List all shelves."""
    return "A, B, M"
@mcp.tool()
def shelf_count(shelf: str) -> int:
    """Count books on a shelf."""
    return 42
if __name__ == "__main__":
    mcp.run()
