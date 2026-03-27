"""
DFS (Depth-First Search) Templates

Use for: exhaustive search, path finding, connected components,
         cycle detection, topological sort.
"""


def dfs_recursive(graph: dict, node: int, visited: set, target: int) -> bool:
    """Check if target is reachable from node."""
    if node == target:
        return True

    visited.add(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            if dfs_recursive(graph, neighbor, visited, target):
                return True

    return False


def dfs_iterative(graph: dict, start: int) -> list:
    """Iterative DFS traversal using explicit stack."""
    visited = set()
    stack = [start]
    order = []

    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                stack.append(neighbor)

    return order


def dfs_grid(grid: list[list[int]], r: int, c: int, visited: set):
    """DFS on a grid — flood fill / island counting pattern."""
    rows, cols = len(grid), len(grid[0])

    if r < 0 or r >= rows or c < 0 or c >= cols:
        return
    if (r, c) in visited or grid[r][c] == 0:
        return

    visited.add((r, c))

    dfs_grid(grid, r + 1, c, visited)
    dfs_grid(grid, r - 1, c, visited)
    dfs_grid(grid, r, c + 1, visited)
    dfs_grid(grid, r, c - 1, visited)


def topological_sort(graph: dict, num_nodes: int) -> list:
    """Kahn's algorithm — BFS-based topological sort."""
    from collections import deque

    in_degree = {i: 0 for i in range(num_nodes)}
    for node in graph:
        for neighbor in graph[node]:
            in_degree[neighbor] = in_degree.get(neighbor, 0) + 1

    queue = deque([n for n in in_degree if in_degree[n] == 0])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return order if len(order) == num_nodes else []  # empty = cycle detected
