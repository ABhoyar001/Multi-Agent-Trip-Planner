from pprint import pprint

from app.planners.planner_service import PlannerService

planner = PlannerService()

for optimization in [
    "distance",
    "cost",
    "time",
]:

    print("\n")
    print("=" * 80)
    print(optimization.upper())
    print("=" * 80)

    result = planner.plan_trip(
        source_city="Mumbai",
        destination_city="Srinagar",
        optimization=optimization,
    )

    pprint(result)