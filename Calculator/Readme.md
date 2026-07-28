# Calculator Module

#### A lightweight, object-oriented calculator implemented in Python for the *Intermediate Programming with Python* sprint at Turing College.

---
### Overview

This project implements a simple, object-oriented calculator that performs basic arithmetic and root operations while maintaining an internal memory.  
It is designed with clean code principles, PEP 8 compliance, and full documentation.

---

### Features

- Addition and subtraction  
- Multiplication and division  
- n-th root calculation  
- Memory reset  
- Error handling for invalid operations  
- Full documentation and PEP 8 compliance

---

### Project Structure

```bash 
Calculator/
├── calculator.py          # Core Calculator class implementation
├── test_calculator.py     # Unit tests using pytest
├── calculator_demo.ipynb  # Jupyter Notebook demonstration
└── Readme.md              # Project documentation
```

---

### Installation

1. Clone this repository.  
2. Open the folder in VS Code or Jupyter Notebook.  
3. Ensure Python 3.8 or higher is installed.  
4. Install pytest if not already available:

```bash
pip install pytest
```

### Usage 

```bash
from calculator import Calculator

calc = Calculator()
calc.add(10)
calc.subtract(3)
calc.multiply(2)
calc.divide(4)
calc.root(2)
calc.reset()
```

### Testing

To run the tests:

```bash
pytest test_calculator.py
```
---

### Testing Overview

The test suite (test_calculator.py) validates:

- Correct results for addition, subtraction, multiplication, and division
- Proper handling of division by zero
- Accurate n-th root calculations
- Memory reset functionality

Run aLL tests with:

```bash
pytest -v
```
---

### Demonstration

To see the calculator in action, open the file calculator_demo.ipynb in Jupyter Notebook.
It provides examples and explanations of each operation step by step.

### Author

*Hussein LOUBANI*


