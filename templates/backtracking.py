"""
Backtracking Template

Use for: generating all combinations, permutations, subsets,
         solving constraint satisfaction problems (Sudoku, N-Queens).

Pattern: choose → explore → un-choose
"""


def subsets(nums: list[int]) -> list[list[int]]:
    """Generate all subsets of nums."""
    result = []

    def backtrack(start: int, current: list):
        result.append(current[:])  # add copy of current subset

        for i in range(start, len(nums)):
            current.append(nums[i])       # choose
            backtrack(i + 1, current)       # explore
            current.pop()                   # un-choose

    backtrack(0, [])
    return result


def permutations(nums: list[int]) -> list[list[int]]:
    """Generate all permutations of nums."""
    result = []

    def backtrack(current: list, remaining: set):
        if not remaining:
            result.append(current[:])
            return

        for num in list(remaining):
            current.append(num)             # choose
            remaining.remove(num)
            backtrack(current, remaining)    # explore
            remaining.add(num)              # un-choose
            current.pop()

    backtrack([], set(nums))
    return result


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    """Find all combinations that sum to target (can reuse elements)."""
    result = []

    def backtrack(start: int, current: list, remaining: int):
        if remaining == 0:
            result.append(current[:])
            return
        if remaining < 0:
            return

        for i in range(start, len(candidates)):
            current.append(candidates[i])
            backtrack(i, current, remaining - candidates[i])  # i, not i+1 (reuse allowed)
            current.pop()

    backtrack(0, [], target)
    return result
