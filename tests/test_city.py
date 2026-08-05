from app.services.city_service import CityService

service = CityService()

print("=" * 40)
print("TOTAL CITIES")
print("=" * 40)

cities = service.get_all_cities()

print(len(cities))

print("=" * 40)

print(service.get_city_by_name("Mumbai"))

print("=" * 40)

print(service.get_city_by_id("C001"))
