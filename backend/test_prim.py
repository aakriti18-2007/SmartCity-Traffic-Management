
import json

from graph import Graph
from prim import prim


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

result = prim(graph.get_graph(), "City Center")

print("\n======= PRIM'S MINIMUM SPANNING TREE =======")

if result:
    for edge in result["edges"]:
        print(
            edge["source"],
            "--",
            edge["destination"],
            ":",
            edge["weight"],
            "km"
        )

    print("\nTotal MST Cost:", result["total_cost"], "km")
else:
    print("MST cannot be created. Graph is disconnected.")
