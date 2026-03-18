# Password Generator (Audited)

Audited and improved version of `password_gen.py` from `scripts/!Audit`.

## What it does
- GUI password generator built with Tkinter
- Uses Python's `secrets` module for cryptographically secure randomness
- Supports configurable length (8-64 in UI)
- Supports uppercase, lowercase, digits, and symbols
- Copy generated password to clipboard

## Run
```bash
python3 password_gen.py
```

## Test
```bash
pytest -q
```

## Validation
```bash
python3 -m py_compile password_gen.py
pytest -q
```
