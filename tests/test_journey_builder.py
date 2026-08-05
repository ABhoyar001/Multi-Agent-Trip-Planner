from app.algorithms.planner_engine import PlannerEngine
from app.planners.journey_builder import JourneyBuilder

planner = PlannerEngine()

builder = JourneyBuilder()

result = planner.plan(
    source="C001",
    destination="C020",
)

journey = builder.build(result)

print("=" * 80)

print("FINAL JOURNEY")

print("=" * 80)

for leg in journey["legs"]:

    print()

    print(f"{leg['from']}  --->  {leg['to']}")

    print(f"Transport : {leg['transport']}")

    print(f"Operator  : {leg['operator']}")

    print(f"Distance  : {leg['distance_km']} km")

    print(f"Fare      : ₹{leg['fare']}")

    print(f"Duration  : {leg['duration_minutes']} minutes")

print()

print("=" * 80)

print("TOTAL DISTANCE")

print(journey["total_distance"])

print("=" * 80)
