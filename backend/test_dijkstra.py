
import json

from graph import Graph
from dijkstra import dijkstra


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


source = "City Center"
destination = "Hospital"

print("\n======= SHORTEST DISTANCE ROUTE =======")

result = dijkstra(
    graph.get_graph(),
    source,
    destination,
    "distance"
)

print(result)


print("\n======= SHORTEST TIME ROUTE =======")

result = dijkstra(
    graph.get_graph(),
    source,
    destination,
    "time"
)

print(result)
