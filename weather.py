from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

@mcp.tool()
def get_weather(location: str) -> str:
    """
    Get the current weather for a given location.

    Args:
        location (str): The location to get the weather for.
    Returns:
    str: the weather is hot and try.
    """
    
    return "The weather is hot and dry."

if __name__ == "__main__":
    mcp.run()