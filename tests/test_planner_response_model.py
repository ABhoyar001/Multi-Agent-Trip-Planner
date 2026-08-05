from app.models.journey import Journey
from app.models.journey_leg import JourneyLeg
from app.models.planner_response import PlannerResponse

leg = JourneyLeg(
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

journey = Journey(
    legs=[leg],
    total_distance_km=150,
    total_duration_minutes=180,
    total_fare=1200,
    total_transfers=0,
    score=100,
    summary="Direct journey by car.",
)

response = PlannerResponse(
    success=True,
    message="Journey found successfully.",
    journey=journey,
    execution_time_ms=42.7,
)

print(response)
