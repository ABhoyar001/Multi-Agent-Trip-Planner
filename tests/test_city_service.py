from app.services.city_service import CityService

city_service = CityService()

print("=" * 50)
print("Testing CityService")
print("=" * 50)

print("\nTotal Cities:")
print(len(city_service.get_all_cities()))

print("\nMumbai:")
print(city_service.get_city_by_name("Mumbai"))

print("\nCity ID C001:")
print(city_service.get_city_by_id("C001"))

print("\nDoes Pune exist?")
print(city_service.city_exists("Pune"))

print("\nDoes Atlantis exist?")
print(city_service.city_exists("Atlantis"))
