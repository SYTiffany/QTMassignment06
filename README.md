# Fibonacci Assignment

This is a small Python project that implements a Fibonacci sequence generator and related utilities. The repository also includes a corrected `factorial` implementation and small pytest test suite used in course exercises.

Repository
- GitHub: https://github.com/SYTiffany/QTMassignment06

Contents
- `factorial.py`: corrected factorial implementation with input validation.
- `tests/`: pytest unit tests for `factorial.py`.
- `data_analysis/analysis.py`: placeholder for analysis scripts.
- `.gitignore`: common Python ignores.

Usage
1. (Optional) Create and activate a virtual environment and install test dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt  # if you add one (pytest is used for tests)
```

2. Run the example functions or import them in Python:

```python
from factorial import factorial

print(factorial(5))  # -> 120
```

Testing

Run tests with pytest from the project root:

```bash
PYTHONPATH=. pytest -q
```

License

This repository is provided for educational purposes.