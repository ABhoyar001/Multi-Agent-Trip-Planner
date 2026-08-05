from app.algorithms.planner_engine import PlannerEngine

planner = PlannerEngine()

optimizations = [
    "distance",
    "cost",
    "time",
]

for optimization in optimizations:

    print("=" * 80)
    print(f"OPTIMIZATION : {optimization.upper()}")
    print("=" * 80)

    result = planner.plan(
        source="C001",
        destination="C020",
        optimization=optimization,
    )

    print(result)
    print()
