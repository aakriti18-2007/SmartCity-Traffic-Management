
def floyd_warshall(graph):

    locations = list(graph.keys())
    n = len(locations)

    distances = {}

    for node in locations:
        distances[node] = {}

        for destination in locations:
            if node == destination:
                distances[node][destination] = 0
            else:
                distances[node][destination] = float("inf")

    # Initialize direct road distances
    for node in locations:
        for neighbor in graph[node]:
            destination = neighbor["location"]
            distances[node][destination] = neighbor["distance"]

    # Floyd-Warshall algorithm
    for intermediate in locations:

        for source in locations:

            for destination in locations:

                new_distance = (
                    distances[source][intermediate]
                    + distances[intermediate][destination]
                )

                if new_distance < distances[source][destination]:
                    distances[source][destination] = new_distance

    return distances
