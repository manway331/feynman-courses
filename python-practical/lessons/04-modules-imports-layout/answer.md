# Modules, Imports, and Project Layout

The formatting function should live in `formatter.py`, and `app.py` should import it and run `main()` under the `__name__` guard.

Verification:
- `python app.py`
- confirm the script prints the formatted name without import errors
