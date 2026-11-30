
import json

from graph import Graph
from floyd_warshall import floyd_warshall


graph = Graph()

with open("../data/city_roads.json", "r") as file:
    data = json.load(file)

for location in data["locations"]:
    graph.add_location(location)

for road in data["roads"]:
    graph.add_road(
        road["source"],
        road["destination"],
        road["distance"],
        road["traffic"]
    )

result = floyd_warshall(graph.get_graph())

print("\n======= ALL PAIRS SHORTEST DISTANCES =======\n")

locations = graph.get_locations()

print("Location".ljust(22), end="")

for location in locations:
    print(location[:10].ljust(12), end="")

print()

for source in locations:

    print(source.ljust(22), end="")

    for destination in locations:

        distance = result[source][destination]

        if distance == float("inf"):
            print("INF".ljust(12), end="")
        else:
            print(str(distance).ljust(12), end="")

    print()
