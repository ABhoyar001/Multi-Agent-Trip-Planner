from app.models.transport_schedule import TransportSchedule

schedule = TransportSchedule(
    schedule_id="SCH001",
    route_id="R001",
    transport_mode="Train",
    operator="Indian Railways",
    departure_time="08:00",
    arrival_time="12:30",
    duration_minutes=270,
    fare=650,
    frequency="Daily"
)

print(schedule)