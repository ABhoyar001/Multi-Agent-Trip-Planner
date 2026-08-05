from app.models.journey import Journey
from app.models.journey_leg import JourneyLeg
from app.models.trip_summary import TripSummary

summary = TripSummary(
    optimization="distance",
    total_distance_km=148,
    total_duration_minutes=120,
    total_cost=850,
    total_legs=1,
)

leg = JourneyLeg(
    source="Mumbai",
    destination="Pune",
    transport="Train",
    operator="Vande Bharat Express",
    distance_km=148,
    fare=850,
    duration_minutes=120,
)

journey = Journey(
    summary=summary,
    legs=[leg],
)

print(journey)

print()

print(journey.model_dump())
