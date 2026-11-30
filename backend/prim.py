
import heapq


def prim(graph, start=None):

    if not graph:
        return None

    if start is None:
        start = next(iter(graph))

    if start not in graph:
        return None

    visited = set()
    min_heap = [(0, start, None)]

    mst_edges = []
    total_cost = 0

    while min_heap:

        weight, current, parent = heapq.heappop(min_heap)

        if current in visited:
            continue

        visited.add(current)

        if parent is not None:
            mst_edges.append({
                "source": parent,
                "destination": current,
                "weight": weight
            })
            total_cost += weight

        for neighbor in graph[current]:

            next_node = neighbor["location"]

            if next_node not in visited:
                heapq.heappush(
                    min_heap,
                    (neighbor["distance"], next_node, current)
                )

    if len(visited) != len(graph):
        return None

    return {
        "edges": mst_edges,
        "total_cost": total_cost
    }
