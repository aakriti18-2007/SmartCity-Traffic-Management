
import json
from graph import Graph
from bfs import bfs
from dfs import dfs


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

start_location = "City Center"

print("\n========== BFS ==========")
print(bfs(graph.get_graph(), start_location))

print("\n========== DFS ==========")
print(dfs(graph.get_graph(), start_location))
