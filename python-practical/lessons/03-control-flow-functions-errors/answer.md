# Control Flow, Functions, and Errors

`normalize_name` should:
- call `strip()`
- call `lower()`
- raise `ValueError` if the cleaned string is empty

`normalize_names` should return:
```python
["ada", "grace", "linus"]
```

Verification:
- run the notebook cell that writes `exercise.py`
- `python exercise.py`
- confirm invalid entries are skipped
