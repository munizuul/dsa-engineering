"""
Dynamic Programming Templates

Framework for approaching any DP problem:
1. Define the state: what does dp[i] represent?
2. Find the recurrence: how does dp[i] relate to previous states?
3. Identify base cases: what are dp[0], dp[1]?
4. Determine traversal order: bottom-up or top-down?
5. Optimize space if possible (often previous row/value suffices)
"""


def dp_1d_template(nums: list[int]) -> int:
    """1D DP: each state depends on previous states.
    Example: Climbing Stairs, House Robber.
    """
    n = len(nums)
    if n == 0:
        return 0

    # dp[i] = optimal value considering elements 0..i
    dp = [0] * n
    dp[0] = nums[0]  # base case

    for i in range(1, n):
        dp[i] = max(
            dp[i - 1],          # skip current
            dp[i - 2] + nums[i]  # take current (skip previous)
        ) if i >= 2 else max(dp[0], nums[i])

    return dp[-1]


def dp_2d_template(text1: str, text2: str) -> int:
    """2D DP: state depends on two indices.
    Example: Longest Common Subsequence, Edit Distance.
    """
    m, n = len(text1), len(text2)

    # dp[i][j] = optimal value for text1[:i] and text2[:j]
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]


def dp_knapsack(weights: list[int], values: list[int], capacity: int) -> int:
    """0/1 Knapsack: pick items to maximize value within weight limit."""
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]  # don't take item i
            if weights[i - 1] <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - weights[i - 1]] + values[i - 1])

    return dp[n][capacity]
