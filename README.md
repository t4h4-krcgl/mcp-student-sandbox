# MCP Student Sandbox

This repository contains small Python exercises focused on debugging, refactoring, and secure coding practice.

## Project Overview

The file [mystery_module.py](mystery_module.py) implements a quadratic equation solver.
It provides a single function that computes real roots for equations in the standard form:

ax^2 + bx + c = 0

## Module: mystery_module.py

### Function

```python
def fn_x(a, b, c):
```

### Behavior

- Computes the discriminant: `d = b**2 - 4*a*c`
- Returns `None` when `d < 0` (no real roots)
- Returns a tuple with two real roots when `d >= 0`:
  - `((-b + sqrt(d)) / (2*a), (-b - sqrt(d)) / (2*a))`

### Input

- `a` (number): coefficient of `x^2`
- `b` (number): coefficient of `x`
- `c` (number): constant term

### Output

- `tuple[float, float]` for real roots
- `None` when roots are not real

## Usage Example

```python
from mystery_module import fn_x

roots = fn_x(1, -3, 2)
print(roots)  # (2.0, 1.0)

no_real_roots = fn_x(1, 0, 1)
print(no_real_roots)  # None
```

## Important Notes

- If `a == 0`, the function may raise a division by zero error because the equation is no longer quadratic.
- Complex roots are not supported; negative discriminant returns `None`.
- Function and variable names are intentionally minimal in this exercise and may be refactored for readability.

## Suggested Improvements

- Rename `fn_x` to a descriptive name, such as `solve_quadratic`.
- Add input validation for `a == 0`.
- Optionally support complex roots using `cmath`.
- Add type hints and unit tests.

## Repository Files

- [mystery_module.py](mystery_module.py): quadratic root computation logic
- [spaghetti_logic.py](spaghetti_logic.py): refactoring/clean code exercise
- [secret_leak.py](secret_leak.py): secure coding exercise
- [failing_calculator.py](failing_calculator.py): bug-fixing exercise
