from mcp.server.fastmcp import FastMCP

calculator = FastMCP(name="CalculatorMCP")

@calculator.tool()
def add(a: float, b: float) -> float:
    return a + b

@calculator.tool()
def subtract(a: float, b: float) -> float:
    return a - b

@calculator.tool()
def multiply(a: float, b: float) -> float:
    return a * b

@calculator.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

if __name__ == "__main__":
    calculator.run(transport="stdio")
