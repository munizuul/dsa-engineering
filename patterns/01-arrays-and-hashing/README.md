# Arrays & Hashing

## When to Use This Pattern

- Need O(1) lookup for previously seen values
- Counting frequencies of elements
- Finding pairs or groups with specific properties (sum, product, anagram)
- Detecting duplicates
- Grouping elements by some computed key

## Core Technique

Trade space (hashmap/hashset) for time. Most array brute-force solutions are O(n²) because they check all pairs. A hashmap reduces this to O(n) by remembering what you've already seen.

## Mental Model

Ask yourself: *"For the current element, do I need to know something about elements I've already processed?"* If yes, store that information in a hashmap.

## Template

```python
# Pattern 1: Complement/pair lookup
def find_pair(nums, target):
    seen = {}  # value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

# Pattern 2: Frequency counting
def frequency_based(nums):
    count = {}  # value -> count
    for num in nums:
        count[num] = count.get(num, 0) + 1
    # Process based on frequencies

# Pattern 3: Grouping by key
def group_by_key(items):
    groups = {}  # computed_key -> [items]
    for item in items:
        key = compute_key(item)  # e.g., sorted tuple for anagrams
        groups.setdefault(key, []).append(item)
    return list(groups.values())
```

## Common Pitfalls

- Forgetting to handle duplicate values in hashmap (overwriting vs appending)
- Off-by-one: storing index before or after the check matters
- Using mutable types (lists) as dictionary keys — use tuples instead

## Problems

| # | Problem | Difficulty | Key Trick | File |
|---|---------|-----------|-----------|------|
| 217 | Contains Duplicate | Easy | HashSet membership check | `217-contains-duplicate.py` |
| 242 | Valid Anagram | Easy | Character frequency comparison | `242-valid-anagram.py` |
| 1 | Two Sum | Easy | Complement lookup in hashmap | `001-two-sum.py` |
| 49 | Group Anagrams | Medium | Sorted string as grouping key | `049-group-anagrams.py` |
| 347 | Top K Frequent Elements | Medium | Bucket sort by frequency | `347-top-k-frequent.py` |
| 271 | Encode and Decode Strings | Medium | Length-prefix encoding | `271-encode-decode-strings.py` |
| 238 | Product of Array Except Self | Medium | Prefix and suffix products | `238-product-except-self.py` |
| 128 | Longest Consecutive Sequence | Medium | HashSet + sequence start detection | `128-longest-consecutive.py` |
| 36 | Valid Sudoku | Medium | HashSet per row/col/box | `036-valid-sudoku.py` |
