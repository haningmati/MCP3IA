
from mcp.server.fastmcp import FastMCP

mcp=FastMCP(name="MyFirstMCP")

@mcp.tool()
def say_hello():
    "function to  say hello"
    return "Hello from mcp3ia4!"


@mcp.tool()
def say_hello1(name: str) -> str:
 """Returns a greeting message."""
 return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run(transport="stdio")
