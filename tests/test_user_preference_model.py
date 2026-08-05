from app.models.user_preference import UserPreference

preference = UserPreference(
    priority="Fastest",
    preferred_transport=["Flight"],
    avoided_transport=["Bus"],
    max_budget=15000,
    max_transfers=2,
    avoid_night_travel=True,
)

print(preference)
