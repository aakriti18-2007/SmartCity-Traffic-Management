
from collections import deque


def bfs(graph, start):
    if start not in graph:
        return []

    visited = set()
    queue = deque([start])
    traversal_order = []

    visited.add(start)

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        for neighbor in graph[current]:
            location = neighbor["location"]

            if location not in visited:
                visited.add(location)
                queue.append(location)

    return traversal_order
