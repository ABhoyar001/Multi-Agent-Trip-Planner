from app.services.transport_schedule_service import (
    TransportScheduleService,
)

service = TransportScheduleService()

print("=" * 60)
print("Transport Schedule Service Test")
print("=" * 60)

print("\nTotal schedules")
print(len(service.get_all_schedules()))

print("\nSchedules for Route R001")
print(service.get_schedules_by_route("R001"))

print("\nTrain schedules")
print(len(service.get_schedules_by_transport("Train")))

print("\nCheapest schedule for R001")
print(service.get_cheapest_schedule("R001"))

print("\nFastest schedule for R001")
print(service.get_fastest_schedule("R001"))