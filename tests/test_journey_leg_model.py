from app.models.journey_leg import JourneyLeg

leg = JourneyLeg(
    source="Mumbai",
    destination="Pune",
    transport_mode="Train",
    operator="Indian Railways",
    departure_time="08:00",
    arrival_time="11:30",
    duration_minutes=210,
    distance_km=150,
    fare=450,
)

print(leg)
