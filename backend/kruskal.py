
def kruskal(graph):

    parent = {}
    rank = {}

    for node in graph:
        parent[node] = node
        rank[node] = 0

    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])
        return parent[node]

    def union(node1, node2):

        root1 = find(node1)
        root2 = find(node2)

        if root1 == root2:
            return False

        if rank[root1] < rank[root2]:
            parent[root1] = root2

        elif rank[root1] > rank[root2]:
            parent[root2] = root1

        else:
            parent[root2] = root1
            rank[root1] += 1

        return True

    edges = []

    for source in graph:
        for neighbor in graph[source]:

            destination = neighbor["location"]

            if source < destination:
                edges.append((
                    neighbor["distance"],
                    source,
                    destination
                ))

    edges.sort()

    mst_edges = []
    total_cost = 0

    for weight, source, destination in edges:

        if union(source, destination):

            mst_edges.append({
                "source": source,
                "destination": destination,
                "weight": weight
            })

            total_cost += weight

    if len(mst_edges) != len(graph) - 1:
        return None

    return {
        "edges": mst_edges,
        "total_cost": total_cost
    }
