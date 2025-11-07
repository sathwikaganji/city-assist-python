import networkx as nx
from app.api.schemas import RouteRequest, RouteResponse

def _load_graph():
    # Demo graph: replace with CSV loader later (data/graphs/sample_city_edges.csv)
    G = nx.Graph()
    edges = [
        ("A","B",10), ("B","C",7), ("A","D",5), ("D","C",5), ("C","E",6), ("B","E",12)
    ]
    for u,v,w in edges:
        G.add_edge(u, v, weight=w)
    return G

def run(req: RouteRequest) -> RouteResponse:
    G = _load_graph()
    # Apply penalties
    H = G.copy()
    penalty = 1.0
    if req.avoid_highways: penalty += 0.2
    if req.prefer_bus_lanes: penalty -= 0.05
    if "accident" in [e.lower() for e in req.events]: penalty += 0.3

    for u,v,data in H.edges(data=True):
        data["weight"] = data["weight"] * penalty

    path = nx.shortest_path(H, req.source, req.target, weight="weight")
    time_min = nx.path_weight(H, path, weight="weight")
    because = f"Penalties applied: {penalty:.2f} due to prefs/events {req.events}"
    return RouteResponse(path=path, travel_time_min=round(time_min,1), because=because)
