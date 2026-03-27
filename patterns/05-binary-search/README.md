# Binary Search

## When to Use This Pattern

- Sorted array + searching for target or boundary
- Minimizing/maximizing a value where feasibility is monotonic
- Search space can be halved each step
- 'Find the minimum value that satisfies X'

## Core Technique

Divide the search space in half each iteration. Works on sorted arrays and on any monotonic predicate (if f(x) is true, then f(x+1) is true).

## Mental Model

Ask yourself: *"Is the search space sorted or monotonic? Can I determine which half to discard based on a condition at the midpoint?"*

## Template

```python
def binary_search_standard(nums, target):
    """Find exact target."""
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def binary_search_leftmost(lo, hi, condition):
    """Find leftmost value where condition is True."""
    while lo < hi:
        mid = (lo + hi) // 2
        if condition(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
```

## Problems

| # | Problem | Difficulty | Key Trick |
|---|---------|-----------|-----------|
| 704 | Binary Search | Easy | Standard binary search |
| 74 | Search a 2D Matrix | Medium | Treat 2D matrix as flattened sorted array |
| 875 | Koko Eating Bananas | Medium | Binary search on answer (eating speed) |
| 33 | Search in Rotated Sorted Array | Medium | Find which half is sorted, decide direction |
| 153 | Find Minimum in Rotated Sorted Array | Medium | Binary search for rotation point |
| 981 | Time Based Key-Value Store | Medium | Binary search on timestamps |
| 4 | Median of Two Sorted Arrays | Hard | Binary search on partition position |
