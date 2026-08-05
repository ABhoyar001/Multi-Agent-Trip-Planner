import heapq

from app.graph.graph_builder import GraphBuilder


class Dijkstra:

    def __init__(self):

        self.graph = GraphBuilder().get_graph()

    def shortest_path(self, start, end):
        """
        Finds the shortest path based on distance.
        """

        pq = [(0, start, [])]

        visited = set()

        while pq:

            current_distance, current_city, path = heapq.heappop(pq)

            if current_city in visited:
                continue

            visited.add(current_city)

            path = path + [current_city]

            if current_city == end:

                return {"distance": current_distance, "path": path}

            for neighbor in self.graph[current_city]:

                if neighbor["destination"] not in visited:

                    heapq.heappush(
                        pq,
                        (
                            current_distance + neighbor["distance"],
                            neighbor["destination"],
                            path,
                        ),
                    )

        return None
