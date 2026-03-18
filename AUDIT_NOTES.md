# Audit Notes - password_gen.py

## Summary
The original script was functional but had UX and robustness gaps, and was difficult to unit test due to all logic being coupled to the GUI class.

## Findings in original
1. `update_preview()` was a no-op, so length slider changes did not update displayed length or password preview.
2. Password generation did not guarantee at least one character from each selected class, which can surprise users who enabled multiple classes.
3. Core generation logic was embedded in GUI methods, making testing and maintenance harder.
4. Clipboard success popup showed the full password in plaintext, increasing shoulder-surfing risk.
5. Minor maintainability issues (imports, duplicated style setup, no explicit validation path for edge constraints).

## Changes made
- Extracted generation logic into pure function `generate_secure_password(options)`.
- Added `PasswordOptions` dataclass for explicit, testable configuration.
- Added input validation:
  - at least one character type must be selected
  - length must be > 0
  - length must be >= number of selected character classes when enforcing class coverage
- Implemented secure Fisher-Yates shuffle using `secrets.randbelow`.
- Implemented `update_preview()` to refresh length label and regenerate preview.
- Bound checkbox changes to regenerate preview immediately.
- Reduced clipboard popup sensitivity by not echoing the password back.

## Behavior intentionally preserved
- Tkinter GUI workflow and controls
- Default options (all classes enabled, length 16)
- Length range in UI (8-64)
- Cryptographically secure randomness via `secrets`
