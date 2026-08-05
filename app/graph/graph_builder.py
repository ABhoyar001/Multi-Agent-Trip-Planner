from collections import defaultdict

from app.services.edge_service import EdgeService


class GraphBuilder:
    """
    Builds an adjacency list graph from edge data.
    """

    def __init__(self):
        self.edge_service = EdgeService()

        self.graph = defaultdict(list)

        self.build_graph()

    def build_graph(self):
        """
        Build a bidirectional weighted graph.
        """

        edges = self.edge_service.get_all_edges()

        for edge in edges:

            self.graph[edge.source].append(
                {
                    "destination": edge.destination,
                    "distance": edge.distance_km,
                    "transport": edge.available_transport,
                    "route_id": edge.route_id,
                }
            )

            # Reverse direction

            self.graph[edge.destination].append(
                {
                    "destination": edge.source,
                    "distance": edge.distance_km,
                    "transport": edge.available_transport,
                    "route_id": edge.route_id,
                }
            )

    def get_graph(self):

        return self.graph

    def get_neighbors(self, city_id):

        return self.graph.get(city_id, [])
