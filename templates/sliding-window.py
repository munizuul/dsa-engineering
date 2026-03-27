"""
Sliding Window Templates

Use for: contiguous subarray/substring problems.
Two variants: fixed-size window and variable-size window.
"""


def fixed_window(nums: list[int], k: int) -> int:
    """Maximum sum of subarray of size k."""
    window_sum = sum(nums[:k])
    max_sum = window_sum

    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]  # slide: add right, remove left
        max_sum = max(max_sum, window_sum)

    return max_sum


def variable_window_longest(s: str) -> int:
    """Longest substring satisfying a constraint.
    Example: longest substring without repeating characters.
    """
    left = 0
    seen = set()
    max_len = 0

    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1

        seen.add(s[right])
        max_len = max(max_len, right - left + 1)

    return max_len


def variable_window_shortest(s: str, target: str) -> str:
    """Shortest substring containing all target characters.
    Example: minimum window substring.
    """
    from collections import Counter

    need = Counter(target)
    missing = len(target)
    left = 0
    best = (float("inf"), 0, 0)  # (length, start, end)

    for right, char in enumerate(s):
        if need[char] > 0:
            missing -= 1
        need[char] -= 1

        while missing == 0:
            if right - left + 1 < best[0]:
                best = (right - left + 1, left, right)

            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1

    return s[best[1]:best[2] + 1] if best[0] != float("inf") else ""
