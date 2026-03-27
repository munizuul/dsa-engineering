# Two Pointers

## When to Use This Pattern

- Array is sorted (or should be sorted first)
- Need to find pairs that satisfy a condition
- Need to compare elements from both ends
- Removing duplicates in-place
- Partitioning an array around a value

## Core Technique

Use two index variables that move toward each other (or in the same direction) to reduce the search space. Sorted input enables skipping impossible combinations by moving the appropriate pointer.

## Mental Model

Ask yourself: *"If I sort the array, can I eliminate candidates by moving pointers based on whether the current result is too small or too large?"*

## Template

```python
def two_pointer_opposite(nums, target):
    """Pointers moving toward each other (sorted array)."""
    left, right = 0, len(nums) - 1
    while left < right:
        current = nums[left] + nums[right]
        if current == target:
            return [left, right]
        elif current < target:
            left += 1
        else:
            right -= 1

def two_pointer_same_direction(nums):
    """Fast/slow pointer or read/write pointer."""
    slow = 0
    for fast in range(len(nums)):
        if condition(nums[fast]):
            nums[slow] = nums[fast]
            slow += 1
    return slow  # new length
```

## Problems

| # | Problem | Difficulty | Key Trick |
|---|---------|-----------|-----------|
| 125 | Valid Palindrome | Easy | Compare from both ends, skip non-alphanumeric |
| 167 | Two Sum II | Medium | Sorted array — move pointers based on sum |
| 15 | 3Sum | Medium | Fix one element, two-pointer on rest. Skip duplicates |
| 11 | Container With Most Water | Medium | Move the shorter side inward (greedy + two pointer) |
| 42 | Trapping Rain Water | Hard | Track left_max and right_max from both ends |
