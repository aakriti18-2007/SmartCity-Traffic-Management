
class Graph:
    def __init__(self):
        self.nodes = {}
        self.edges = []

    def add_location(self, name):
        if name not in self.nodes:
            self.nodes[name] = []

    def add_road(self, source, destination, distance, traffic=1):
        if source not in self.nodes or destination not in self.nodes:
            raise ValueError("Both locations must exist.")

        if distance <= 0:
            raise ValueError("Distance must be positive.")

        if not 1 <= traffic <= 5:
            raise ValueError("Traffic must be between 1 and 5.")

        road = {
            "source": source,
            "destination": destination,
            "distance": distance,
            "traffic": traffic
        }

        self.edges.append(road)

        self.nodes[source].append({
            "location": destination,
            "distance": distance,
            "traffic": traffic
        })

        self.nodes[destination].append({
            "location": source,
            "distance": distance,
            "traffic": traffic
        })

    def get_locations(self):
        return list(self.nodes.keys())

    def get_roads(self):
        return self.edges

    def get_neighbors(self, location):
        return self.nodes.get(location, [])

    def get_travel_time(self, distance, traffic):
        # Simulated travel time in minutes
        return (distance / 30) * 60 * (1 + (traffic - 1) * 0.25)

    def get_graph(self):
        return self.nodes
