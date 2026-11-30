
from flask import Flask, jsonify, request, render_template
from flask_cors import CORS

import json
from pathlib import Path
from math import isfinite

# ==========================================
# IMPORT GRAPH ALGORITHMS
# ==========================================

from graph import Graph
from bfs import bfs
from dfs import dfs
from dijkstra import dijkstra
from floyd_warshall import floyd_warshall
from prim import prim
from kruskal import kruskal


# ==========================================
# FLASK CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR.parent / "frontend"
DATA_FILE = BASE_DIR.parent / "data" / "city_roads.json"

app = Flask(
    __name__,
    template_folder=str(FRONTEND_DIR),
    static_folder=str(FRONTEND_DIR),
    static_url_path="/static"
)

CORS(app)


# ==========================================
# LOAD CITY DATA
# ==========================================

def load_city():

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    city = Graph()

    for location in data["locations"]:
        city.add_location(location)

    for road in data["roads"]:
        city.add_road(
            road["source"],
            road["destination"],
            road["distance"],
            road["traffic"]
        )

    return city


city = load_city()


# ==========================================
# SAVE CITY DATA
# ==========================================

def save_city():

    data = {
        "locations": city.get_locations(),
        "roads": city.get_roads()
    }

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# ==========================================
# WEBSITE PAGE ROUTES
# ==========================================

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard_page():
    return render_template("dashboard.html")


@app.route("/map")
def map_page():
    return render_template("map.html")


@app.route("/routes")
def routes_page():
    return render_template("routes.html")


@app.route("/algorithms")
def algorithms_page():
    return render_template("algorithms.html")


@app.route("/analytics")
def analytics_page():
    return render_template("analytics.html")


@app.route("/admin")
def admin_page():
    return render_template("admin.html")


# ==========================================
# DASHBOARD API
# ==========================================

@app.route("/api/dashboard")
def dashboard():

    locations = city.get_locations()
    roads = city.get_roads()

    average_traffic = (
        sum(road["traffic"] for road in roads) / len(roads)
        if roads else 0
    )

    return jsonify({
        "total_locations": len(locations),
        "total_roads": len(roads),
        "average_traffic": round(average_traffic, 2),
        "congested_roads": sum(
            1 for road in roads if road["traffic"] >= 4
        ),
        "locations": locations
    })


# ==========================================
# LOCATION API
# ==========================================

@app.route("/api/locations")
def locations():
    return jsonify(city.get_locations())


# ==========================================
# ROAD API - GET ALL ROADS
# ==========================================

@app.route("/api/roads", methods=["GET"])
def roads():
    return jsonify(city.get_roads())


# ==========================================
# ADD NEW ROAD API
# ==========================================

@app.route("/api/roads", methods=["POST"])
def add_road():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Valid JSON request data is required"}), 400

    source = data.get("source")
    destination = data.get("destination")
    distance = data.get("distance")
    traffic = data.get("traffic", 3)

    # Validate locations

    if not isinstance(source, str) or source not in city.get_graph():
        return jsonify({"error": "Invalid source location"}), 400

    if not isinstance(destination, str) or destination not in city.get_graph():
        return jsonify({"error": "Invalid destination location"}), 400

    if source == destination:
        return jsonify({
            "error": "Source and destination cannot be the same"
        }), 400

    # Validate distance

    if (
        isinstance(distance, bool)
        or not isinstance(distance, (int, float))
        or not isfinite(distance)
        or distance <= 0
    ):
        return jsonify({
            "error": "Distance must be a positive number"
        }), 400

    # Validate traffic

    if (
        isinstance(traffic, bool)
        or not isinstance(traffic, int)
        or not 1 <= traffic <= 5
    ):
        return jsonify({
            "error": "Traffic must be an integer between 1 and 5"
        }), 400

    # Prevent duplicate roads

    for road in city.get_roads():

        same_road = (
            road["source"] == source and
            road["destination"] == destination
        )

        reverse_road = (
            road["source"] == destination and
            road["destination"] == source
        )

        if same_road or reverse_road:
            return jsonify({
                "error": "This road already exists"
            }), 409

    # Add road to graph

    city.add_road(
        source,
        destination,
        distance,
        traffic
    )

    # Save changes permanently

    try:
        save_city()

    except OSError:
        # Roll back the in-memory addition if saving fails
        city.edges.pop()
        city.nodes[source].pop()
        city.nodes[destination].pop()

        return jsonify({
            "error": "Road could not be saved"
        }), 500

    return jsonify({
        "message": "Road added successfully",
        "road": {
            "source": source,
            "destination": destination,
            "distance": distance,
            "traffic": traffic
        }
    }), 201


# ==========================================
# BREADTH FIRST SEARCH (BFS)
# ==========================================

@app.route("/api/bfs", methods=["POST"])
def run_bfs():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Request data is required"}), 400

    start = data.get("start")

    if start not in city.get_graph():
        return jsonify({"error": "Invalid starting location"}), 400

    return jsonify({
        "algorithm": "BFS",
        "result": bfs(city.get_graph(), start)
    })


# ==========================================
# DEPTH FIRST SEARCH (DFS)
# ==========================================

@app.route("/api/dfs", methods=["POST"])
def run_dfs():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Request data is required"}), 400

    start = data.get("start")

    if start not in city.get_graph():
        return jsonify({"error": "Invalid starting location"}), 400

    return jsonify({
        "algorithm": "DFS",
        "result": dfs(city.get_graph(), start)
    })


# ==========================================
# DIJKSTRA SHORTEST PATH
# ==========================================

@app.route("/api/dijkstra", methods=["POST"])
def run_dijkstra():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Request data is required"}), 400

    start = data.get("start")
    destination = data.get("destination")
    weight_type = data.get("weight_type", "distance")

    if start not in city.get_graph():
        return jsonify({"error": "Invalid starting location"}), 400

    if destination not in city.get_graph():
        return jsonify({"error": "Invalid destination"}), 400

    if weight_type not in ["distance", "time"]:
        return jsonify({"error": "Invalid weight type"}), 400

    result = dijkstra(
        city.get_graph(),
        start,
        destination,
        weight_type
    )

    if result is None:
        return jsonify({"error": "Route not found"}), 404

    return jsonify(result)


# ==========================================
# FLOYD-WARSHALL ALGORITHM
# ==========================================

@app.route("/api/floyd-warshall")
def run_floyd():

    result = floyd_warshall(city.get_graph())

    safe_result = {
        source: {
            destination: (
                distance if distance != float("inf") else None
            )
            for destination, distance in destinations.items()
        }
        for source, destinations in result.items()
    }

    return jsonify(safe_result)


# ==========================================
# PRIM MINIMUM SPANNING TREE
# ==========================================

@app.route("/api/prim")
def run_prim():

    result = prim(city.get_graph())

    return jsonify(result)


# ==========================================
# KRUSKAL MINIMUM SPANNING TREE
# ==========================================

@app.route("/api/kruskal")
def run_kruskal():

    result = kruskal(city.get_graph())

    return jsonify(result)


# ==========================================
# TRAFFIC UPDATE API
# ==========================================

@app.route("/api/traffic", methods=["POST"])
def update_traffic():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Request data is required"}), 400

    source = data.get("source")
    destination = data.get("destination")
    traffic = data.get("traffic")

    if (
        isinstance(traffic, bool)
        or not isinstance(traffic, int)
        or not 1 <= traffic <= 5
    ):
        return jsonify({
            "error": "Traffic must be an integer between 1 and 5"
        }), 400

    for road in city.get_roads():

        if (
            road["source"] == source and
            road["destination"] == destination
        ) or (
            road["source"] == destination and
            road["destination"] == source
        ):

            old_traffic = road["traffic"]
            road["traffic"] = traffic

            for neighbor in city.get_neighbors(source):
                if neighbor["location"] == destination:
                    neighbor["traffic"] = traffic

            for neighbor in city.get_neighbors(destination):
                if neighbor["location"] == source:
                    neighbor["traffic"] = traffic

            try:
                save_city()

            except OSError:

                road["traffic"] = old_traffic

                for neighbor in city.get_neighbors(source):
                    if neighbor["location"] == destination:
                        neighbor["traffic"] = old_traffic

                for neighbor in city.get_neighbors(destination):
                    if neighbor["location"] == source:
                        neighbor["traffic"] = old_traffic

                return jsonify({
                    "error": "Traffic update could not be saved"
                }), 500

            return jsonify({
                "message": "Traffic updated successfully",
                "road": road
            })

    return jsonify({"error": "Road not found"}), 404


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":
    app.run(debug=True, port=5000)
