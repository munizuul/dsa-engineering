"""
BFS (Breadth-First Search) Templates

Use for: shortest path in unweighted graphs, level-order traversal,
         finding nearest/minimum-step solutions.
"""

from collections import deque


def bfs_graph(graph: dict, start: int, target: int) -> int:
    """Shortest path in unweighted graph. Returns distance or -1."""
    queue = deque([(start, 0)])  # (node, distance)
    visited = {start}

    while queue:
        node, dist = queue.popleft()

        if node == target:
            return dist

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))

    return -1  # target not reachable


def bfs_grid(grid: list[list[int]], start: tuple, target: tuple) -> int:
    """Shortest path in a grid. 0 = passable, 1 = wall."""
    rows, cols = len(grid), len(grid[0])
    queue = deque([(start[0], start[1], 0)])  # (row, col, distance)
    visited = {start}
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    while queue:
        r, c, dist = queue.popleft()

        if (r, c) == target:
            return dist

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] == 0:
                visited.add((nr, nc))
                queue.append((nr, nc, dist + 1))

    return -1


def bfs_level_order(root) -> list[list]:
    """Level-order traversal of a binary tree."""
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)

    return result
