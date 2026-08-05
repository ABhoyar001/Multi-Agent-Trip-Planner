from app.models.planner_request import PlannerRequest
from app.models.user_preference import UserPreference

request = PlannerRequest(
    source="Mumbai",
    destination="Leh",
    preference=UserPreference(
        priority="Fastest", preferred_transport=["Flight"], max_budget=15000
    ),
    departure_date="2026-09-15",
    departure_time="08:00",
)

print(request)
