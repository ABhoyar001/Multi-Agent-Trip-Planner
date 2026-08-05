from app.models.journey import Journey
from app.models.journey_leg import JourneyLeg

leg1 = JourneyLeg(
    source="Mumbai",
    destination="Pune",
    transport_mode="Car",
    operator="Self Drive",
    departure_time="08:00",
    arrival_time="11:00",
    duration_minutes=180,
    distance_km=150,
    fare=1200,
)

leg2 = JourneyLeg(
    source="Pune",
    destination="Delhi",
    transport_mode="Flight",
    operator="IndiGo",
    departure_time="13:00",
    arrival_time="15:10",
    duration_minutes=130,
    distance_km=1400,
    fare=6500,
)

journey = Journey(
    legs=[leg1, leg2],
    total_distance_km=1550,
    total_duration_minutes=310,
    total_fare=7700,
    total_transfers=1,
    score=92.5,
    summary="Fastest route with one transfer.",
)

print(journey)
