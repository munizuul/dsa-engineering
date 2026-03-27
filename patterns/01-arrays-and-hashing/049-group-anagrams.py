"""
Problem: Group Anagrams (LeetCode #49)
Difficulty: Medium
Pattern: Arrays & Hashing — Grouping by Computed Key
URL: https://leetcode.com/problems/group-anagrams/

Approach:
    For each string, compute a canonical key that's the same for all
    anagrams. The simplest key: sort the characters. All anagrams
    produce the same sorted string. Group by this key using a hashmap.

Key Insight:
    The sorted version of a string is an invariant for all its anagrams.
    "eat", "tea", "ate" all sort to "aet". Using this as a dict key
    groups them automatically. Alternative: use a tuple of character
    counts (faster for long strings since no sorting needed).

Time: O(n * k log k) — n strings, each of length k (sorting each)
Space: O(n * k) — storing all strings in the hashmap

Alternative: O(n * k) using count-tuple as key (no sorting)
"""

from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = defaultdict(list)

    for s in strs:
        # Sort-based key (simple, readable)
        key = tuple(sorted(s))
        groups[key].append(s)

    return list(groups.values())


def group_anagrams_optimal(strs: list[str]) -> list[list[str]]:
    """O(n*k) approach using character count as key."""
    groups = defaultdict(list)

    for s in strs:
        # Count-based key (faster for long strings)
        count = [0] * 26
        for c in s:
            count[ord(c) - ord("a")] += 1
        groups[tuple(count)].append(s)

    return list(groups.values())


# --- Tests ---
if __name__ == "__main__":
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    # Sort inner lists and outer list for comparison
    result_sorted = sorted([sorted(g) for g in result])
    assert result_sorted == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]

    assert group_anagrams([""]) == [[""]]
    assert group_anagrams(["a"]) == [["a"]]
    print("All tests passed")
