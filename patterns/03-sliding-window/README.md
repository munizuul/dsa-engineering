# Sliding Window

## When to Use This Pattern

- Finding subarrays/substrings with specific properties
- Maximum/minimum sum of a contiguous subarray of size k
- Longest/shortest substring with certain character constraints
- Any problem involving contiguous sequences

## Core Technique

Maintain a window [left, right] that expands by moving right and contracts by moving left. Track the window state (sum, character count, etc.) incrementally — don't recompute from scratch.

## Mental Model

Ask yourself: *"Am I looking for a contiguous subarray/substring? Can I grow the window when the constraint is satisfied and shrink it when violated?"*

## Template

```python
def sliding_window_variable(s):
    """Variable-size window — find longest/shortest valid window."""
    left = 0
    window_state = {}  # track what's in the window
    result = 0

    for right in range(len(s)):
        # Expand: add s[right] to window state
        update_state(window_state, s[right])

        # Contract: shrink window while invalid
        while not is_valid(window_state):
            remove_state(window_state, s[left])
            left += 1

        # Update result (window [left, right] is valid)
        result = max(result, right - left + 1)

    return result
```

## Problems

| # | Problem | Difficulty | Key Trick |
|---|---------|-----------|-----------|
| 121 | Best Time to Buy and Sell Stock | Easy | Track min price seen so far, compute max profit |
| 3 | Longest Substring Without Repeating | Medium | Set-based window, shrink on duplicate |
| 424 | Longest Repeating Character Replacement | Medium | Window size - max_freq <= k |
| 567 | Permutation in String | Medium | Fixed-size window with character count matching |
| 76 | Minimum Window Substring | Hard | Variable window, track required character counts |
| 239 | Sliding Window Maximum | Hard | Monotonic deque to track max in window |
