"""
Problem: Top K Frequent Elements (LeetCode #347)
Difficulty: Medium
Pattern: Arrays & Hashing — Frequency Counting + Bucket Sort
URL: https://leetcode.com/problems/top-k-frequent-elements/

Approach:
    Count frequencies with a hashmap, then use bucket sort: create
    an array where index = frequency and value = list of elements
    with that frequency. Walk backwards to get top k.

Key Insight:
    Bucket sort avoids the O(n log n) cost of sorting or the O(n log k)
    cost of a heap. Since frequencies are bounded by n, we can create
    n+1 buckets and collect results in O(n). This is one of the few
    cases where bucket sort gives a genuine advantage.

Time: O(n) — counting + bucket fill + collection
Space: O(n) — frequency map + buckets
"""


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    # Step 1: Count frequencies
    count = {}
    for num in nums:
        count[num] = count.get(num, 0) + 1

    # Step 2: Bucket sort — index = frequency, value = elements
    # Frequency can be at most len(nums)
    buckets = [[] for _ in range(len(nums) + 1)]
    for num, freq in count.items():
        buckets[freq].append(num)

    # Step 3: Collect top k by walking backwards (highest freq first)
    result = []
    for freq in range(len(buckets) - 1, 0, -1):
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:
                return result

    return result


# --- Tests ---
if __name__ == "__main__":
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert top_k_frequent([1], 1) == [1]
    assert sorted(top_k_frequent([1, 2], 2)) == [1, 2]
    print("All tests passed")
