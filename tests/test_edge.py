from app.services.edge_service import EdgeService

service = EdgeService()

print("=" * 40)

print("TOTAL ROUTES")

print("=" * 40)

print(len(service.get_all_edges()))

print("=" * 40)

print(service.get_neighbors("C001"))

print("=" * 40)

print(service.get_distance("C001", "C002"))

print("=" * 40)

print(service.get_available_transport("C001", "C002"))