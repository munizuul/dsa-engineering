"""
Problem: Contains Duplicate (LeetCode #217)
Difficulty: Easy
Pattern: Arrays & Hashing — HashSet Membership
URL: https://leetcode.com/problems/contains-duplicate/

Approach:
    Add each number to a set. Before adding, check if it's already
    present. If yes, we found a duplicate. Sets give O(1) lookup.

Key Insight:
    A set is the right tool when you only care about existence,
    not position or count. It's the simplest application of
    trading space for time.

Time: O(n) — single pass
Space: O(n) — set stores up to n elements
"""


def contains_duplicate(nums: list[int]) -> bool:
    seen = set()

    for num in nums:
        if num in seen:
            return True
        seen.add(num)

    return False


# --- Tests ---
if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) == True
    assert contains_duplicate([1, 2, 3, 4]) == False
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) == True
    print("All tests passed")
