# Common Mistakes & Lessons

A running log of errors made during practice. Review before interviews.

## Template

```
### [Problem Name] — [Date]
**Mistake**: What I did wrong
**Root Cause**: Why I made this error
**Fix**: How to avoid it next time
```

---

*Add entries here as you solve problems. The most valuable interview prep
is reviewing your own mistakes, not solving new problems.*

---

### Example: Two Sum — Day 1
**Mistake**: Tried to use two nested loops first (O(n²))
**Root Cause**: Didn't immediately think of hashmap complement pattern
**Fix**: For any "find pair" problem, ALWAYS consider hashmap first. If the
brute force is O(n²) with two loops, there's almost certainly an O(n)
hashmap solution.

### Example: Binary Search — Day X
**Mistake**: Off-by-one error — used `left <= right` when I should have used `left < right`
**Root Cause**: Confused the two binary search variants (find exact vs find boundary)
**Fix**: Exact target uses `left <= right`. Boundary finding uses `left < right`.
Write this at the top of every binary search before coding.
