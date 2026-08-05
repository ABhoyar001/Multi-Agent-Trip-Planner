from app.services.edge_service import EdgeService

edge_service = EdgeService()

print("=" * 50)
print("Testing EdgeService")
print("=" * 50)

print("\nTotal Edges:")
print(len(edge_service.get_all_edges()))

print("\nNeighbours of C001:")
print(edge_service.get_neighbors("C001"))

print("\nEdge C001 -> C002:")
print(edge_service.find_edge("C001", "C002"))

print("\nDoes C001 -> C002 exist?")
print(edge_service.edge_exists("C001", "C002"))

print("\nDoes C001 -> C999 exist?")
print(edge_service.edge_exists("C001", "C999"))