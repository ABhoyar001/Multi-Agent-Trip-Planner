from app.models.edge import Edge

edge = Edge(
    route_id="R001",
    source="C001",
    destination="C002",
    distance_km=150,
    available_transport=["Car", "Bus", "Train"],
)

print(edge)
