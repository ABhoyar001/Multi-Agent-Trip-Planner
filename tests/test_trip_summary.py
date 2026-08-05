from app.models.trip_summary import TripSummary

summary = TripSummary(
    optimization="cost",
    total_distance_km=1450,
    total_duration_minutes=930,
    total_cost=4200,
    total_legs=4,
)

print(summary)

print()

print(summary.model_dump())
