"""Report helper (not part of AppStore Manager).

Print-debugging of the faulty function from the Task 7 assignment,
the fixed version and the optimized version from optimization.py.

Usage: python -B debug_demo.py <project_dir>
"""
import os
import sys

sys.path.insert(0, os.path.abspath(sys.argv[1]))
from optimization import find_missing_app_ids, optimized_missing_ids


def find_missing_buggy(app_ids, n):
    """Copy of the function given in the assignment, with debug prints."""
    missing = []
    for k in range(1, n):
        print("  DEBUG k =", k, "| k in app_ids:", k in app_ids)
        if k not in app_ids:
            missing.append(k)
    print("  DEBUG last k checked:", k, "| expected last k:", n)
    return missing


def find_missing_fixed_debug(app_ids, n):
    """Fixed version (range(1, n + 1)) with the same debug prints."""
    missing = []
    for k in range(1, n + 1):
        print("  DEBUG k =", k, "| k in app_ids:", k in app_ids)
        if k not in app_ids:
            missing.append(k)
    print("  DEBUG last k checked:", k, "| expected last k:", n)
    return missing


app_ids = [1, 2, 4]
n = 5
print("Input:", app_ids, "n =", n)
print("Expected result: [3, 5]")
print()
print("Step 1. Faulty version from the assignment: range(1, n)")
print("Result:", find_missing_buggy(app_ids, n))
print()
print("Step 2. Fixed version: range(1, n + 1)")
print("Result:", find_missing_fixed_debug(app_ids, n))
print()
print("Step 3. Project functions (optimization.py)")
print("find_missing_app_ids :", find_missing_app_ids(app_ids, n))
print("optimized_missing_ids:", optimized_missing_ids(app_ids, n))
