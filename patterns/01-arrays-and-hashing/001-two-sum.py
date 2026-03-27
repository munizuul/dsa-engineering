"""
Problem: Two Sum (LeetCode #1)
Difficulty: Easy
Pattern: Arrays & Hashing — Complement Lookup
URL: https://leetcode.com/problems/two-sum/

Approach:
    For each number, calculate the complement (target - num).
    Check if complement exists in our hashmap. If yes, we found
    the pair. If no, store current number and its index.

Key Insight:
    Instead of checking all pairs (O(n²)), we trade O(n) space
    for O(n) time by remembering what we've seen. The hashmap
    turns a nested loop into a single pass.

Time: O(n) — single pass through the array
Space: O(n) — hashmap stores up to n elements
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}  # value -> index

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []  # no solution found (problem guarantees one exists)


# --- Tests ---
if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    print("All tests passed")
