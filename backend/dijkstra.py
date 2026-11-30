
import heapq


def dijkstra(graph, start, destination, weight_type="distance"):

    if start not in graph or destination not in graph:
        return None

    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        if current_node == destination:
            break

        for neighbor in graph[current_node]:

            next_node = neighbor["location"]

            if weight_type == "time":
                distance = neighbor["distance"]
                traffic = neighbor["traffic"]
                weight = (distance / 30) * 60 * (
                    1 + (traffic - 1) * 0.25
                )
            else:
                weight = neighbor["distance"]

            new_distance = current_distance + weight

            if new_distance < distances[next_node]:

                distances[next_node] = new_distance
                previous[next_node] = current_node

                heapq.heappush(
                    priority_queue,
                    (new_distance, next_node)
                )

    if distances[destination] == float("inf"):
        return None

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    return {
        "path": path,
        "total_cost": round(distances[destination], 2),
        "weight_type": weight_type
    }
