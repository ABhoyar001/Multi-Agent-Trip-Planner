from app.algorithms.planner_engine import PlannerEngine

planner = PlannerEngine()

for optimization in ["distance", "cost", "time"]:

    print("=" * 70)
    print(f"Optimization: {optimization}")
    print("=" * 70)

    result = planner.plan(
        source="C001",
        destination="C020",
        optimization=optimization,
    )

    print(result)
    print()
