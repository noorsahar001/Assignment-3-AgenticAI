from agents import function_tool

# Define your tools here
@function_tool("add")
def add(a: int, b: int) -> int:
    """Returns the sum of two numbers."""
    return a + b

@function_tool("subtract")
def subtract(a:int, b:int) -> int:
    """Returns the different between two numbers."""
    return a - b

@function_tool("multiply")
def multiply(a:int, b:int) -> int:
    """Returns the product of two numbers."""
    return a * b

@function_tool("divide")
def divide (a:int, b:int) -> int:
    """Returns the quotient of two numbers."""
    return a / b