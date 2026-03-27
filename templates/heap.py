"""
Heap / Priority Queue Templates

Use for: top-K problems, merge K sorted lists, running median,
         any problem needing efficient min/max tracking.

Python's heapq is a MIN heap. For max heap, negate values.
"""

import heapq


def top_k_smallest(nums: list[int], k: int) -> list[int]:
    """Find K smallest elements using a max-heap of size K."""
    # Use negative values for max-heap behavior
    heap = []
    for num in nums:
        heapq.heappush(heap, -num)
        if len(heap) > k:
            heapq.heappop(heap)
    return [-x for x in heap]


def merge_k_sorted(lists: list[list[int]]) -> list[int]:
    """Merge K sorted lists into one sorted list."""
    heap = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))  # (value, list_index, element_index)

    result = []
    while heap:
        val, li, ei = heapq.heappop(heap)
        result.append(val)
        if ei + 1 < len(lists[li]):
            heapq.heappush(heap, (lists[li][ei + 1], li, ei + 1))

    return result


class MedianFinder:
    """Running median using two heaps."""
    def __init__(self):
        self.small = []  # max-heap (negated) for lower half
        self.large = []  # min-heap for upper half

    def add_num(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))

        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def find_median(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2
