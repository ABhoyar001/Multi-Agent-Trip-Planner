from app.models.journey_leg import JourneyLeg

leg = JourneyLeg(
    source="Mumbai",
    destination="Pune",
    transport="Train",
    operator="Vande Bharat Express",
    distance_km=148,
    fare=850,
    duration_minutes=140,
)

print(leg)

print()

print(leg.model_dump())
