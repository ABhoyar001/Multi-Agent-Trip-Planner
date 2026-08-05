from app.graph.graph_builder import GraphBuilder

graph = GraphBuilder()

print("=" * 60)
print("GRAPH CREATED")
print("=" * 60)

neighbors = graph.get_neighbors("C001")

print(f"Neighbors of C001: {len(neighbors)}")

for neighbor in neighbors:
    print(neighbor)