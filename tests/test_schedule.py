from app.services.transport_schedule_service import TransportScheduleService

service = TransportScheduleService()

print("=" * 40)

print("TOTAL SCHEDULES")

print("=" * 40)

print(len(service.get_all_schedules()))

print("=" * 40)

print(service.get_fastest_schedule("R001"))

print("=" * 40)

print(service.get_cheapest_schedule("R001"))