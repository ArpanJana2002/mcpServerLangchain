from mcp.server.fastmcp import FastMCP

mcp = FastMCP("math")

@mcp.tool()
def add(a:int, b:int) -> float:
    """__Summery__
        Add two numbers together
    """
    return a + b

@mcp.tool()
def multiplt(a:int, b:int) -> float:
    """__Summery__
        Multiply two numbers together
    """
    return a * b

@mcp.tool()
def divide(a:int, b:int) -> float:
    """__Summery__
        Divide two numbers together
    """
    return a / b

if __name__ == "__main__":
    mcp.run(transport="stdio")
