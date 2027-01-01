# Reproduction

Use Python 3.11 or later from the repository root.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

The supplied script optimizes over nonnegative exchangeable shell weights matching the exact binomial moments for r=1 and 2 at three finite sizes. It computes failure for the stated permutation, including the partially covered shell, and compares a universal rank lower bound for the optimizing state. The linear program uses floating point. It tests feasibility and differences from independent preparation without claiming finite-size minimax equality.

## Example output

```text
20 1 0.1066667 0.0102995
20 2 0.0361429 0.0102995
40 1 0.0888889 0.0049003
40 2 0.0212156 0.0049003
80 1 0.0703297 0.0008204
80 2 0.0118702 0.0008204
Moment matching and failure bounds passed.
```

The final digits may vary with the numerical libraries. The script tests finite instances. The [proof](../science/moment-shells.md) establishes the quantified result.
