
def dfs(graph, start):
    if start not in graph:
        return []

    visited = set()
    traversal_order = []

    def explore(location):
        visited.add(location)
        traversal_order.append(location)

        for neighbor in graph[location]:
            next_location = neighbor["location"]

            if next_location not in visited:
                explore(next_location)

    explore(start)

    return traversal_order
