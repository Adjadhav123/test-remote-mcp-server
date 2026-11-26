from fastmcp import FastMCP 
import random 
import json 


mcp = FastMCP("Simple Remote Server")

@mcp.tool
def add(a: int, b: int) -> int:
    """Function used to add two numbers"""

    return a + b 

@mcp.tool
def random_number(min_val: int = 1, max_val: int = 100) -> int:
    """Generate the random number within the range."""

    return random.randint(min_val, max_val)


@mcp.resource("info://server")
def sever_info() -> str:
    """Get the information about this server"""

    info = {
        "name": "Simple calculator Server",
        "version": "1.0.0",
        "description": "Basic mcp server",
        "tools": ["add", "random_number"],
        "author": "aditya",
    }

    return json.dumps(info, indent=2)


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)




