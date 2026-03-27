# DSA Engineering

Systematic problem-solving practice organized by pattern. Each solution includes the approach, key insight, and complexity analysis. Pattern READMEs explain when to recognize and apply each technique.

Based on the [NeetCode 150](https://neetcode.io/roadmap) roadmap, structured for deep understanding rather than speed-grinding.

## Progress: 0 / 150

| # | Pattern | Problems | Solved | Status |
|---|---------|----------|--------|--------|
| 01 | [Arrays & Hashing](patterns/01-arrays-and-hashing/) | 9 | 0 | ⬜ |
| 02 | [Two Pointers](patterns/02-two-pointers/) | 5 | 0 | ⬜ |
| 03 | [Sliding Window](patterns/03-sliding-window/) | 6 | 0 | ⬜ |
| 04 | [Stack](patterns/04-stack/) | 7 | 0 | ⬜ |
| 05 | [Binary Search](patterns/05-binary-search/) | 7 | 0 | ⬜ |
| 06 | [Linked List](patterns/06-linked-list/) | 11 | 0 | ⬜ |
| 07 | [Trees](patterns/07-trees/) | 15 | 0 | ⬜ |
| 08 | [Graphs](patterns/08-graphs/) | 13 | 0 | ⬜ |
| 09 | [1D Dynamic Programming](patterns/09-dynamic-programming-1d/) | 12 | 0 | ⬜ |
| 10 | [2D Dynamic Programming](patterns/10-dynamic-programming-2d/) | 8 | 0 | ⬜ |
| 11 | [Greedy](patterns/11-greedy/) | 8 | 0 | ⬜ |
| 12 | [Intervals](patterns/12-intervals/) | 6 | 0 | ⬜ |
| 13 | [Backtracking](patterns/13-backtracking/) | 7 | 0 | ⬜ |
| 14 | [Heap / Priority Queue](patterns/14-heap-priority-queue/) | 7 | 0 | ⬜ |
| 15 | [Tries](patterns/15-tries/) | 3 | 0 | ⬜ |
| 16 | [Advanced Graphs](patterns/16-advanced-graphs/) | 6 | 0 | ⬜ |
| 17 | [Bit Manipulation](patterns/17-bit-manipulation/) | 7 | 0 | ⬜ |
| 18 | [Math & Geometry](patterns/18-math-and-geometry/) | 8 | 0 | ⬜ |

## Repository Structure

```
dsa-engineering/
├── README.md                  ← You are here
├── patterns/
│   ├── 01-arrays-and-hashing/
│   │   ├── README.md          ← Pattern explanation + when to use
│   │   ├── 001-two-sum.py     ← Solution with approach & key insight
│   │   └── ...
│   ├── 02-two-pointers/
│   └── ...
├── templates/                 ← Reusable code patterns extracted from solutions
│   ├── binary-search.py
│   ├── bfs.py
│   ├── dfs.py
│   └── ...
└── notes/
    ├── pattern-decision-tree.md  ← "Which pattern fits this problem?"
    ├── complexity-cheatsheet.md  ← Big-O reference for common operations
    └── common-mistakes.md        ← Errors I've made and how to avoid them
```

## Solution Format

Every solution follows this structure:

```python
"""
Problem: [Name] (LeetCode #[N])
Difficulty: Easy | Medium | Hard
Pattern: [Which pattern this belongs to]
URL: https://leetcode.com/problems/[slug]/

Approach:
  [2-3 sentence explanation of the strategy]

Key Insight:
  [The non-obvious "aha" moment that makes the solution click]

Time: O(?) | Space: O(?)
"""

def solution(params):
    # Clean, readable implementation
    pass
```

## How I Use This

1. **Learning**: Each pattern folder has a README explaining the pattern, when to recognize it, and a code template
2. **Practice**: Solve problems in pattern order, building intuition for each technique
3. **Revision**: Before interviews, skim the `templates/` folder and `pattern-decision-tree.md`
4. **Reference**: The "Key Insight" in each solution captures the core learning

## Language

All solutions in **Python 3.11+** — optimized for interview readability and speed of implementation.
