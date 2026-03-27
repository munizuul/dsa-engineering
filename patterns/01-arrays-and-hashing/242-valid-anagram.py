"""
Problem: Valid Anagram (LeetCode #242)
Difficulty: Easy
Pattern: Arrays & Hashing — Frequency Counting
URL: https://leetcode.com/problems/valid-anagram/

Approach:
    Count character frequencies in both strings. If the frequency
    maps are identical, the strings are anagrams. We can also use
    a single counter: increment for s, decrement for t, check all zeros.

Key Insight:
    Anagrams are just rearrangements — they have identical character
    distributions. Frequency counting captures this invariant in O(n).
    The single-counter approach avoids creating two separate maps.

Time: O(n) — where n is the length of the strings
Space: O(1) — at most 26 characters (constant alphabet size)
"""


def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    count = {}

    for c in s:
        count[c] = count.get(c, 0) + 1

    for c in t:
        count[c] = count.get(c, 0) - 1
        if count[c] < 0:
            return False

    return True


# --- Tests ---
if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") == True
    assert is_anagram("rat", "car") == False
    assert is_anagram("", "") == True
    assert is_anagram("a", "ab") == False
    print("All tests passed")
