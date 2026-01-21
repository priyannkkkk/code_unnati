from flask import Flask, render_template, request, jsonify
import csv
import heapq

app = Flask(__name__)

# -----------------------------
# CONSTANTS (MODEL ASSUMPTIONS)
# -----------------------------
AVERAGE_DISTANCE_PER_LEG = 800   # km
AVERAGE_SPEED = 800              # km/hour

# -----------------------------
# LOAD GRAPH FROM CSV
# -----------------------------
def load_graph(file_path):
    graph = {}

    with open(file_path, 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        next(reader)  # skip header

        for row in reader:
            try:
                src = row[3]
                dst = row[5]

                if src == "\\N" or dst == "\\N":
                    continue

                src = int(src)
                dst = int(dst)

                graph.setdefault(src, []).append(dst)

            except:
                continue

    return graph


graph = load_graph("routes.csv")
airport_ids = sorted(graph.keys())

# -----------------------------
# DIJKSTRA SHORTEST PATH
# -----------------------------
def dijkstra(graph, start, end):
    heap = [(0, start)]
    dist = {node: float('inf') for node in graph}
    parent = {}

    dist[start] = 0

    while heap:
        cost, node = heapq.heappop(heap)

        if node == end:
            break

        for neighbor in graph.get(node, []):
            new_cost = cost + 1
            if new_cost < dist.get(neighbor, float('inf')):
                dist[neighbor] = new_cost
                parent[neighbor] = node
                heapq.heappush(heap, (new_cost, neighbor))

    if start != end and end not in parent:
        return None

    path = []
    cur = end
    while cur != start:
        path.append(cur)
        cur = parent.get(cur)
        if cur is None:
            return None
    path.append(start)
    path.reverse()

    return path

# -----------------------------
# ROUTES
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html", airports=airport_ids)

@app.route("/find-route", methods=["POST"])
def find_route():
    data = request.json
    src = int(data["source"])
    dst = int(data["destination"])

    path = dijkstra(graph, src, dst)

    if not path:
        return jsonify({"success": False})

    stops = len(path) - 1
    distance = stops * AVERAGE_DISTANCE_PER_LEG
    time = round(distance / AVERAGE_SPEED, 2)

    return jsonify({
        "success": True,
        "path": path,
        "stops": stops,
        "distance": distance,
        "time": time
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000, debug=True)
