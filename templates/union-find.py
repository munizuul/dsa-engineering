"""
Union-Find (Disjoint Set Union) Template

Use for: connected components, cycle detection in undirected graphs,
         Kruskal's MST, grouping elements by equivalence relation.
"""


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        """Find root with path compression."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """Union by rank. Returns False if already connected."""
        px, py = self.find(x), self.find(y)
        if px == py:
            return False

        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1

        self.components -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


# Usage example:
# uf = UnionFind(10)
# uf.union(0, 1)
# uf.union(1, 2)
# uf.connected(0, 2)  # True
# uf.components        # 8 (10 - 2 unions)
