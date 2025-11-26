"""Simple calculator module for CI/CD demonstration."""


def add(num1: float, num2: float) -> float:
    """Add two numbers and return the result."""
    return num1 + num2


def subtract(num1: float, num2: float) -> float:
    """Subtract second number from first and return the result."""
    return num1 - num2


def multiply(num1: float, num2: float) -> float:
    """Multiply two numbers and return the result."""
    return num1 * num2


def divide(num1: float, num2: float) -> float:
    """Divide first number by second and return the result."""
    if num2 == 0:
        raise ValueError("Cannot divide by zero")
    return num1 / num2


if __name__ == "__main__":
    print(f"5 + 3 = {add(5, 3)}")
    print(f"5 - 3 = {subtract(5, 3)}")
    print(f"5 * 3 = {multiply(5, 3)}")
    print(f"5 / 3 = {divide(5, 3)}")
    