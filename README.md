# Fibonacci Assignment

This is a small Python project that implements a Fibonacci sequence generator and related utilities.

Contents
- `fib.py`: contains the Fibonacci sequence functions (list generator, generator version, and nth value).
- `tests/`: unit tests for the functions (pytest-compatible).
- `.gitignore`: common Python ignores.

Usage
1. Install dependencies (if any):

   ```bash
   pip install -r requirements.txt
   ```

2. Run the module or import the functions:

   ```python
   from fib import fibonacci, fibonacci_gen, fibonacci_nth

   print(fibonacci(8))        # -> [0, 1, 1, 2, 3, 5, 8, 13]
   print(list(fibonacci_gen(5)))
   print(fibonacci_nth(7))    # -> 13
   ```

Testing

Run tests with pytest:

```bash
pytest
```

License

This repository is provided for educational purposes.