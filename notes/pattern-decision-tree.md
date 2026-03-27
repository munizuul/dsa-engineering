# Pattern Decision Tree

A flowchart for identifying which pattern a problem needs.
Read the problem statement, then walk through these questions:

## Step 1: What's the input?

**Sorted array?**
→ Binary Search or Two Pointers

**Unsorted array?**
→ Go to Step 2

**String?**
→ Often Sliding Window or Hashing. Go to Step 2

**Tree?**
→ DFS (recursive) or BFS (level-order). Go to Step 3

**Graph?**
→ BFS (shortest path), DFS (exhaustive), Union-Find (components). Go to Step 4

**No specific data structure?**
→ Likely Math, DP, or Greedy. Go to Step 5

## Step 2: What's the question asking?

**Find a pair/triplet with a property (sum, product)?**
→ Two Pointers (if sorted) or HashMap (if unsorted)

**Find a subarray/substring with a property?**
→ **Contiguous?** → Sliding Window
→ **Non-contiguous?** → Dynamic Programming

**Find duplicates or count frequencies?**
→ HashMap / HashSet

**Find next greater/smaller element?**
→ Monotonic Stack

**Generate all combinations/permutations?**
→ Backtracking

**Find top K elements?**
→ Heap / Priority Queue

## Step 3: Tree-specific

**Need level-by-level processing?** → BFS
**Need path from root to leaf?** → DFS
**Need to validate a property (BST, balanced)?** → DFS with constraints
**Need lowest common ancestor?** → DFS with two targets

## Step 4: Graph-specific

**Shortest path (unweighted)?** → BFS
**Shortest path (weighted)?** → Dijkstra (or Bellman-Ford if negative weights)
**Connected components?** → Union-Find or DFS
**Dependency ordering?** → Topological Sort
**Cycle detection?** → DFS with coloring or Union-Find

## Step 5: Optimization problems

**Can I prove greedy choice property?** → Greedy
  (Each local optimal choice leads to global optimal)

**Overlapping subproblems + optimal substructure?** → Dynamic Programming
  (Same subproblem solved multiple times)

**Search space can be halved?** → Binary Search on Answer

## Quick Reference

| Signal in Problem | Pattern |
|---|---|
| "sorted array" | Binary Search / Two Pointers |
| "subarray" / "substring" | Sliding Window |
| "all combinations" / "all permutations" | Backtracking |
| "shortest path" | BFS (unweighted) / Dijkstra (weighted) |
| "connected" / "union" | Union-Find |
| "top k" / "kth largest" | Heap |
| "maximum/minimum with constraints" | DP or Greedy |
| "next greater" / "next smaller" | Monotonic Stack |
| "prefix" / "autocomplete" | Trie |
| "intervals" / "overlapping" | Sort + Merge / Sweep Line |
