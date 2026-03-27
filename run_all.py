#!/usr/bin/env python3
"""
Run all solutions in the repo and report results.

Usage:
    python run_all.py              # Run everything
    python run_all.py 01           # Run only pattern 01 (arrays-and-hashing)
    python run_all.py --failed     # Re-run only previously failed solutions
"""

import subprocess
import sys
import os
import time
from pathlib import Path


def find_solutions(pattern_filter=None):
    """Find all .py solution files in patterns/."""
    base = Path(__file__).parent / "patterns"
    solutions = []

    for pattern_dir in sorted(base.iterdir()):
        if not pattern_dir.is_dir():
            continue

        if pattern_filter and pattern_filter not in pattern_dir.name:
            continue

        for py_file in sorted(pattern_dir.glob("*.py")):
            if py_file.name == "README.md" or py_file.name.startswith("_"):
                continue
            solutions.append(py_file)

    return solutions


def run_solution(path):
    """Run a single solution file. Returns (passed, time_seconds, error_msg)."""
    start = time.time()
    try:
        result = subprocess.run(
            [sys.executable, str(path)],
            capture_output=True,
            text=True,
            timeout=10,  # 10 second timeout per solution
        )
        elapsed = time.time() - start

        if result.returncode == 0:
            return True, elapsed, None
        else:
            error = result.stderr.strip() or result.stdout.strip()
            return False, elapsed, error

    except subprocess.TimeoutExpired:
        return False, 10.0, "TIMEOUT (>10s)"
    except Exception as e:
        return False, 0, str(e)


def main():
    pattern_filter = None
    if len(sys.argv) > 1 and sys.argv[1] != "--failed":
        pattern_filter = sys.argv[1]

    solutions = find_solutions(pattern_filter)

    if not solutions:
        print("No solution files found.")
        return

    print(f"\n{'='*60}")
    print(f"  DSA Engineering — Running {len(solutions)} solutions")
    print(f"{'='*60}\n")

    passed = 0
    failed = 0
    failures = []
    total_time = 0

    for sol in solutions:
        # Display relative path for cleaner output
        rel_path = sol.relative_to(Path(__file__).parent)
        short_name = f"{sol.parent.name}/{sol.name}"

        ok, elapsed, error = run_solution(sol)
        total_time += elapsed

        if ok:
            passed += 1
            print(f"  \u2705  {short_name:<55} ({elapsed:.2f}s)")
        else:
            failed += 1
            failures.append((short_name, error))
            print(f"  \u274C  {short_name:<55} ({elapsed:.2f}s)")

    # Summary
    print(f"\n{'='*60}")
    print(f"  Results: {passed} passed, {failed} failed, {passed + failed} total")
    print(f"  Time:    {total_time:.2f}s")
    print(f"{'='*60}")

    if failures:
        print(f"\n  Failed solutions:\n")
        for name, error in failures:
            print(f"    \u274C {name}")
            if error:
                # Show first 3 lines of error
                for line in error.split("\n")[:3]:
                    print(f"       {line}")
            print()

    # Exit with error code if any failures
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
