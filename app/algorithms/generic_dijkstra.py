import heapq

from app.graph.graph_builder import GraphBuilder


class GenericDijkstra:
    """
    Generic Dijkstra Algorithm.

    The weight of each edge is determined by the
    weight_function passed by the PlannerEngine.
    """

    def __init__(self):

        self.graph = GraphBuilder().get_graph()

    def find_route(
        self,
        start: str,
        destination: str,
        weight_function,
        optimization: str,
    ):

        priority_queue = []

        heapq.heappush(priority_queue, (0, start, []))

        visited = set()

        while priority_queue:

            current_weight, current_city, path = heapq.heappop(priority_queue)

            if current_city in visited:
                continue

            visited.add(current_city)

            path = path + [current_city]

            if current_city == destination:

                return {
                    "optimization": optimization,
                    "total_weight": current_weight,
                    "path": path,
                }

            neighbors = self.graph.get(current_city, [])

            for edge in neighbors:

                next_city = edge["destination"]

                if next_city in visited:
                    continue

                edge_weight = weight_function(edge)

                heapq.heappush(
                    priority_queue,
                    (
                        current_weight + edge_weight,
                        next_city,
                        path,
                    ),
                )

        return None
