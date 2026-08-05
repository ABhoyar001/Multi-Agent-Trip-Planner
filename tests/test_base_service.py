from app.services.base_service import BaseService

service = BaseService("cities.json")

print(len(service.get_raw_data()))
