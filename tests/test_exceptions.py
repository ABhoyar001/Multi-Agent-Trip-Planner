from app.exceptions.city_not_found import CityNotFoundException

try:
    raise CityNotFoundException("Mars")

except Exception as e:
    print(type(e).__name__)
    print(e)
