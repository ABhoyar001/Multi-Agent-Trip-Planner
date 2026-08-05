from pprint import pprint

from app.planners.planner_service import PlannerService

planner = PlannerService()

journey = planner.plan_trip(
    source_city="Mumbai",
    destination_city="Srinagar",
    optimization="cost",
)

print(type(journey))
print()

pprint(journey.model_dump())
