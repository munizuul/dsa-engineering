# Stack

## When to Use This Pattern

- Matching parentheses/brackets
- Evaluating expressions (postfix, infix)
- Finding next greater/smaller element
- Backtracking through a sequence
- Any problem with nested or LIFO structure

## Core Technique

Use a stack to defer processing until later. Push items when you can't process them yet, pop when you can. Monotonic stacks maintain a sorted invariant for next-greater/smaller problems.

## Mental Model

Ask yourself: *"Do I need to remember something for later, and will I process it in reverse order?"* If yes, it's a stack.

## Template

```python
def monotonic_stack(nums):
    """Find next greater element for each position."""
    result = [-1] * len(nums)
    stack = []  # indices of elements waiting for their next greater

    for i, num in enumerate(nums):
        while stack and nums[stack[-1]] < num:
            idx = stack.pop()
            result[idx] = num
        stack.append(i)

    return result
```

## Problems

| # | Problem | Difficulty | Key Trick |
|---|---------|-----------|-----------|
| 20 | Valid Parentheses | Easy | Push open, pop and match on close |
| 155 | Min Stack | Medium | Auxiliary stack tracking minimum at each level |
| 150 | Evaluate Reverse Polish Notation | Medium | Push operands, pop two on operator |
| 22 | Generate Parentheses | Medium | DFS/backtracking with stack-like counting |
| 739 | Daily Temperatures | Medium | Monotonic decreasing stack of indices |
| 853 | Car Fleet | Medium | Sort by position, stack of arrival times |
| 84 | Largest Rectangle in Histogram | Hard | Monotonic stack to find left/right bounds |
