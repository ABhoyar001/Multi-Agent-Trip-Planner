from app.services.city_service import CityService

service = CityService()

print("=" * 50)

print(service.get_all()[:2])

print("=" * 50)

print(service.find(state="Maharashtra"))

print("=" * 50)

print(service.exists("city_id", "C001"))

print("=" * 50)

print(service.get_by_id("city_id", "C001"))
