from app.algorithms.dijkstra import Dijkstra

planner = Dijkstra()

result = planner.shortest_path("C001", "C020")

print("=" * 60)
print(result)
print("=" * 60)
