import math
import re
from typing import Union

class Calculator:
    """
    A simple calculator that performs arithmetic operations
    and stores the latest result in memory.

    Attributes
    ----------
    memory : float
        Current stored result, starts at 0.

    Methods
    -------
    add(value: float) -> float
        Adds a number to memory and returns the new result.
    subtract(value: float) -> float
        Subtracts a number from memory and returns the new result.
    multiply(value: float) -> float
        Multiplies memory by a number and returns the new result.
    divide(value: float) -> float
        Divides memory by a number and returns the new result.
    root(n: float) -> float
        Takes the n-th root of the number in memory.
    reset() -> float
        Resets memory to 0 and returns it.
    """

    def __init__(self) -> None:
        """Initialize calculator with memory set to 0."""
        self.memory: float = 0.0

    def add(self, value: float) -> float:
        """Add a number to memory."""
        self.memory += value
        return self.memory

    def subtract(self, value: float) -> float:
        """Subtract a number from memory."""
        self.memory -= value
        return self.memory

    def multiply(self, value: float) -> float:
        """Multiply memory by a number."""
        self.memory *= value
        return self.memory

    def divide(self, value: float) -> Union[float, ZeroDivisionError]:
        """
        Divide memory by a number.

        Returns
        -------
        float
            Updated memory value after division.

        Raises
        ------
        ZeroDivisionError
            If the value is 0.
        """
        if value == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        self.memory /= value
        return self.memory

    def root(self, n: float) -> Union[float, ValueError]:
        """
        Take the n-th root of the current memory value.

        Returns
        -------
        float
            Updated memory value after taking the root.

        Raises
        ------
        ValueError
            If n is 0 or if memory is negative and n is even.
        """
        if n == 0:
            raise ValueError("Cannot take zeroth root.")
        if self.memory < 0 and n % 2 == 0:
            raise ValueError("Cannot take even root of a negative number.")
        self.memory = math.copysign(abs(self.memory) ** (1 / n), self.memory)
        return self.memory

    def reset(self) -> float:
        """Reset calculator memory to zero."""
        self.memory = 0.0
        return self.memory
    
def print_help() -> None:
    print(
        "\nAvailable commands:\n"
        " add <number>      or  + <number>      e.g., add 5      | + -3.5\n"
        " subtract <number> or  - <number>      e.g., subtract 2 | - 4\n"
        " multiply <number> or  * <number> or x <number>\n"
        "                                            e.g., multiply 3 | * 0.5 | x -2\n"
        " divide <number>   or  / <number>      e.g., divide 4   | / 2.5\n"
        " root <n>                               e.g., root 2     | root 3\n"
        " reset                                 reset memory to 0\n"
        " show                                  display current memory\n"
        " help                                  show this help\n"
        " exit                                  quit the calculator\n"
    )

def match_command(command: str) -> str | None:
    """
    Matches a user command with regex and returns the operation type.

    Parameters
    ----------
    command : str
        The input command from the user.

    Returns
    -------
    str | None
        Returns the operation type if matched, otherwise None.
    """
    patterns = {
        "add": r"^(add|\+)\s+(-?\d+(\.\d+)?)$",
        "subtract": r"^(subtract|-)\s+(-?\d+(\.\d+)?)$",
        "multiply": r"^(multiply|\*|x)\s+(-?\d+(\.\d+)?)$",
        "divide": r"^(divide|/)\s+(-?\d+(\.\d+)?)$",
        "root": r"^(root)\s+(-?\d+(\.\d+)?)$",
        "simple": r"^(reset|show|exit|help)$"
    }

    for name, pattern in patterns.items():
        if re.match(pattern, command):
            return name
    return None

def main() -> None:
    """Command-line interface for interactive calculator use."""
    calc = Calculator()
    print_help()

    while True:

        command = input("Enter operation: ").strip().lower()
        operation = match_command(command)

        if operation == "add":
            value = float(command.split()[1])
            print("Result:", calc.add(value))

        elif operation == "subtract":
            value = float(command.split()[1])
            print("Result:", calc.subtract(value))

        elif operation == "multiply":
            value = float(command.split()[1])
            print("Result:", calc.multiply(value))

        elif operation == "divide":
            try:
                value = float(command.split()[1])
                print("Result:", calc.divide(value))
            except ZeroDivisionError as e:
                print(e)

        elif operation == "root":
            try:
                n = float(command.split()[1])
                print("Result:", calc.root(n))
            except ValueError as e:
                print(e)

        elif command == "reset":
            print("Memory reset to:", calc.reset())

        elif command == "show":
            print("Current memory:", calc.memory)

        elif command == "help":
            print_help()

        elif command == "exit":
            print("Goodbye!")
            break

        else:
            print("Invalid operation. Try Again or type 'help' for options.")


if __name__ == "__main__":
    main()