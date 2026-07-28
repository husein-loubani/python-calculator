import pytest
from calculator import Calculator, match_command

GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"


@pytest.fixture
def calc():
    return Calculator()


def test_add(calc):
    """Test adding positive, negative, and float numbers."""
    try:
        assert calc.add(10) == 10
        assert calc.add(-5) == 5
        assert round(calc.add(2.5), 2) == 7.5
        print(f"{GREEN}:) test_add passed successfully!{RESET}")
    except AssertionError:
        print(f"{RED}:( test_add failed!{RESET}")
        raise


def test_subtract(calc):
    """Test subtracting positive, negative, and float numbers."""
    try:
        calc.reset()
        calc.add(15)
        assert calc.subtract(3) == 12
        assert calc.subtract(-2) == 14
        assert round(calc.subtract(0.5), 2) == 13.5
        print(f"{GREEN}:) test_subtract passed successfully!{RESET}")
    except AssertionError:
        print(f"{RED}:( test_subtract failed!{RESET}")
        raise


def test_multiply(calc):
    """Test multiplying by positive, negative, and float numbers."""
    try:
        calc.reset()
        calc.add(5)
        assert calc.multiply(3) == 15
        assert calc.multiply(-2) == -30
        assert round(calc.multiply(0.5), 2) == -15.0
        print(f"{GREEN}:) test_multiply passed successfully!{RESET}")
    except AssertionError:
        print(f"{RED}:( test_multiply failed!{RESET}")
        raise


def test_divide(calc):
    """Test dividing by positive, negative, and float numbers."""
    try:
        calc.reset()
        calc.add(10)
        assert calc.divide(2) == 5
        assert calc.divide(-1) == -5
        assert round(calc.divide(2.5), 2) == -2.0
        with pytest.raises(ZeroDivisionError):
            calc.divide(0)
        print(f"{GREEN}:) test_divide passed successfully!{RESET}")
    except AssertionError:
        print(f"{RED}:( test_divide failed!{RESET}")
        raise


def test_root(calc):
    """Test square, cube, and fractional roots including negatives."""
    try:
        calc.reset()
        calc.add(16)
        assert round(calc.root(2), 5) == 4
        calc.reset()
        calc.add(27)
        assert round(calc.root(3), 5) == 3
        calc.reset()
        calc.add(-27)
        assert round(calc.root(3), 5) == -3
        print(f"{GREEN}:) test_root passed successfully!{RESET}")
    except AssertionError:
        print(f"{RED}:( test_root failed!{RESET}")
        raise


def test_root_invalid_cases(calc):
    """Test invalid roots such as 0 and even roots of negatives."""
    try:
        calc.add(9)
        with pytest.raises(ValueError):
            calc.root(0)
        calc.reset()
        calc.add(-16)
        with pytest.raises(ValueError):
            calc.root(2)
        print(f"{GREEN}:) test_root_invalid_cases passed successfully!{RESET}")
    except AssertionError:
        print(f"{RED}:( test_root_invalid_cases failed!{RESET}")
        raise


def test_reset(calc):
    """Test memory reset functionality."""
    try:
        calc.add(50)
        assert calc.reset() == 0
        assert calc.memory == 0
        print(f"{GREEN}:) test_reset passed successfully!{RESET}")
    except AssertionError:
        print(f"{RED}:( test_reset failed!{RESET}")
        raise


def test_match_command_valid():
    """Test that valid commands are correctly matched."""
    try:
        assert match_command("add 5") == "add"
        assert match_command("+ -3.5") == "add"
        assert match_command("subtract 2") == "subtract"
        assert match_command("multiply 4") == "multiply"
        assert match_command("/ 8.0") == "divide"
        assert match_command("root 3") == "root"
        assert match_command("reset") == "simple"
        assert match_command("show") == "simple"
        print(f"{GREEN}:) test_match_command_valid passed successfully!{RESET}")
    except AssertionError:
        print(f"{RED}:( test_match_command_valid failed!{RESET}")
        raise


def test_match_command_invalid():
    """Test that invalid commands return None."""
    try:
        assert match_command("addition 5") is None
        assert match_command("devide 3") is None
        assert match_command("rootof2") is None
        assert match_command("") is None
        print(f"{GREEN}:) test_match_command_invalid passed successfully!{RESET}")
    except AssertionError:
        print(f"{RED}:( test_match_command_invalid failed!{RESET}")
        raise