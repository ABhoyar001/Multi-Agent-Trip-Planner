from app.models.trip_request import TripRequest

trip = TripRequest(
    source="Mumbai",
    destination="Delhi",
    optimization="cost",
    passengers=2,
    max_budget=5000,
    preferred_transport=["Train", "Bus"],
)

print(trip)

print()

print(trip.model_dump())
