from app.services.edge_service import EdgeService

edge_service = EdgeService()

print("=" * 60)
print("Testing EdgeService")
print("=" * 60)

print("\nTotal Edges")
print("----------------")
print(len(edge_service.get_all_edges()))

print("\nNeighbours of C001")
print("----------------")
print(edge_service.get_neighbors("C001"))

print("\nFind Edge C001 -> C002")
print("----------------")
print(edge_service.find_edge("C001", "C002"))

print("\nEdge Exists?")
print("----------------")
print(edge_service.edge_exists("C001", "C002"))

print("\nDistance")
print("----------------")
print(edge_service.get_distance("C001", "C002"))

print("\nAvailable Transport")
print("----------------")
print(edge_service.get_available_transport("C001", "C002"))

print("\nInvalid Route")
print("----------------")
print(edge_service.find_edge("C001", "C999"))
