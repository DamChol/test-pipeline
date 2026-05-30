# Test Strategy: mod(a, b) — modulo operation

## BDD Scenarios (Given / When / Then)

### Happy Path
| # | Given | When | Then |
|---|-------|------|------|
| 1 | a=10, b=3 | mod() | 1 |
| 2 | a=12, b=4 (exact division) | mod() | 0 |
| 3 | a=3, b=5 (a < b) | mod() | 3 |
| 4 | a=0, b=5 | mod() | 0 |

### Negative Numbers
| # | Given | When | Then |
|---|-------|------|------|
| 5 | a=-1, b=3 | mod() | 2 (math modulo, always non-negative) |
| 6 | a=-10, b=3 | mod() | 2 |
| 7 | a=7, b=-3 | mod() | 1 |
| 8 | a=-7, b=-3 | mod() | 2 |

### Edge Cases
| # | Given | When | Then |
|---|-------|------|------|
| 9 | a=5, b=0 | mod() | ZeroDivisionError |
| 10 | a=5.5, b=2 (floats) | mod() | 1.5 |
| 11 | a=1_000_000, b=999 (large) | mod() | 1 |
| 12 | a=1, b=1 | mod() | 0 |

## TDD Phase
- **RED**: Write all tests first — they MUST fail because `mod()` does not exist yet.
- **GREEN** (Developer's job later): Implement `mod()` to pass all tests.
- **REFACTOR** (Developer's job later): Optimize without breaking tests.

## Coverage
- Unit tests: all numeric types (int, float)
- Edge cases: division by zero, negative operands, large numbers, identity
- Structure: unittest.TestCase grouped logically with BDD-style docstrings
