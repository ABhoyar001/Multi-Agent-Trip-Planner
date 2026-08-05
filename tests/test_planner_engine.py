from app.algorithms.planner_engine import PlannerEngine

planner = PlannerEngine()

result = planner.plan(
    source="C001",
    destination="C020",
)

print("=" * 60)
print("PLANNER RESULT")
print("=" * 60)

print(result)
