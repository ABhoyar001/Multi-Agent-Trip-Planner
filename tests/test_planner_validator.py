from app.validators.planner_validator import PlannerValidator

validator = PlannerValidator()

print("Valid Request")
validator.validate(
    "Mumbai",
    "Delhi",
    "distance",
)
print("Passed")

print()

print("Invalid Optimization")

try:
    validator.validate(
        "Mumbai",
        "Delhi",
        "fastest",
    )
except Exception as e:
    print(type(e).__name__)
    print(e)

print()

print("Unknown City")

try:
    validator.validate(
        "Mumbai",
        "Gotham",
        "distance",
    )
except Exception as e:
    print(type(e).__name__)
    print(e)

print()

print("Same City")

try:
    validator.validate(
        "Mumbai",
        "Mumbai",
        "distance",
    )
except Exception as e:
    print(type(e).__name__)
    print(e)
