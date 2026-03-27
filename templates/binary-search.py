"""
Binary Search Templates

Three variants for different use cases:
1. Find exact target in sorted array
2. Find leftmost (first) position satisfying a condition
3. Find rightmost (last) position satisfying a condition
"""


def find_exact(nums: list[int], target: int) -> int:
    """Find index of target, or -1 if not found."""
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


def find_leftmost(lo: int, hi: int, condition) -> int:
    """Find smallest value in [lo, hi] where condition(x) is True.
    Assumes: if condition(x) is True, then condition(x+1) is also True.
    """
    while lo < hi:
        mid = (lo + hi) // 2
        if condition(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def find_rightmost(lo: int, hi: int, condition) -> int:
    """Find largest value in [lo, hi] where condition(x) is True.
    Assumes: if condition(x) is True, then condition(x-1) is also True.
    """
    while lo < hi:
        mid = (lo + hi + 1) // 2  # Note: ceiling division to avoid infinite loop
        if condition(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo
