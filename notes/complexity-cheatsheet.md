# Complexity Cheatsheet

## Data Structure Operations

| Data Structure | Access | Search | Insert | Delete | Notes |
|---|---|---|---|---|---|
| Array | O(1) | O(n) | O(n) | O(n) | O(1) append (amortized) |
| HashMap | - | O(1) avg | O(1) avg | O(1) avg | O(n) worst case |
| HashSet | - | O(1) avg | O(1) avg | O(1) avg | O(n) worst case |
| Linked List | O(n) | O(n) | O(1)* | O(1)* | *if you have the node |
| Stack | O(n) | O(n) | O(1) | O(1) | push/pop are O(1) |
| Queue | O(n) | O(n) | O(1) | O(1) | enqueue/dequeue O(1) |
| Binary Heap | - | O(n) | O(log n) | O(log n) | peek min/max O(1) |
| BST (balanced) | O(log n) | O(log n) | O(log n) | O(log n) | AVL, Red-Black |
| Trie | - | O(k) | O(k) | O(k) | k = key length |

## Sorting Algorithms

| Algorithm | Best | Average | Worst | Space | Stable? |
|---|---|---|---|---|---|
| Python sort (Timsort) | O(n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | No |
| Counting Sort | O(n+k) | O(n+k) | O(n+k) | O(k) | Yes |
| Bucket Sort | O(n) | O(n) | O(n²) | O(n) | Yes |

## Common Time Complexities (Ordered)

O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2^n) < O(n!)

| Complexity | n=10 | n=100 | n=1000 | n=10⁶ | Feasible? |
|---|---|---|---|---|---|
| O(1) | 1 | 1 | 1 | 1 | Always |
| O(log n) | 3 | 7 | 10 | 20 | Always |
| O(n) | 10 | 100 | 1000 | 10⁶ | Always |
| O(n log n) | 33 | 664 | 10K | 20M | Usually |
| O(n²) | 100 | 10K | 1M | 10¹² | n < 10⁴ |
| O(2^n) | 1024 | 10³⁰ | ∞ | ∞ | n < 25 |
| O(n!) | 3.6M | ∞ | ∞ | ∞ | n < 12 |

## Interview Rule of Thumb

- n ≤ 10: O(n!) or O(2^n) — brute force / backtracking
- n ≤ 25: O(2^n) — bitmask DP
- n ≤ 100: O(n³) — triple nested loop / Floyd-Warshall
- n ≤ 1000: O(n²) — nested loops / 2D DP
- n ≤ 10⁵: O(n log n) — sorting / binary search / heap
- n ≤ 10⁶: O(n) — linear scan / hashmap / two pointers
- n ≤ 10⁹: O(log n) or O(1) — binary search on answer / math
