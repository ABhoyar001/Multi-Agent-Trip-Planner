# Edge Service
from collections import defaultdict
from typing import Dict, List, Optional

from app.models.edge import Edge
from app.services.base_service import BaseService


class EdgeService(BaseService):
    """
    Service responsible for managing route connections
    between cities.
    """

    def __init__(self):
        super().__init__("edges.json")

        # Convert JSON dictionaries into Edge models
        self.edges: List[Edge] = [Edge(**edge) for edge in self.data]

        # Graph Representation
        # {
        #   "C001": ["C002", "C005"],
        #   "C002": ["C001", "C003"],
        # }
        self.graph: Dict[str, List[str]] = defaultdict(list)

        self._build_graph()

    def _build_graph(self):
        """
        Builds an adjacency list from all edges.
        """

        for edge in self.edges:

            # Forward direction
            self.graph[edge.source].append(edge.destination)

            # Reverse direction
            # (Assuming all routes are bidirectional)
            self.graph[edge.destination].append(edge.source)

    def get_all_edges(self) -> List[Edge]:
        """
        Returns all route connections.
        """
        return self.edges

    def get_neighbors(self, city_id: str) -> List[str]:
        """
        Returns all neighbouring city IDs.
        """

        return self.graph.get(city_id, [])

    def find_edge(self, source: str, destination: str) -> Optional[Edge]:
        """
        Finds the edge connecting source and destination.
        """

        for edge in self.edges:

            if edge.source == source and edge.destination == destination:
                return edge

            # Since our graph is bidirectional,
            # also check reverse direction.
            if edge.source == destination and edge.destination == source:
                return edge

        return None

    def edge_exists(self, source: str, destination: str) -> bool:
        """
        Checks if an edge exists.
        """

        return self.find_edge(source, destination) is not None

    def get_distance(self, source: str, destination: str) -> Optional[float]:
        """
        Returns distance between two cities.
        """

        edge = self.find_edge(source, destination)

        if edge:
            return edge.distance_km

        return None

    def get_available_transport(self, source: str, destination: str) -> List[str]:
        """
        Returns available transport modes
        between two cities.
        """

        edge = self.find_edge(source, destination)

        if edge:
            return edge.available_transport

        return []
