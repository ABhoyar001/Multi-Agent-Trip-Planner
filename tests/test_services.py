# from app.services.base_service import BaseService
from app.services.base_service import BaseService

service = BaseService("cities.json")
print((service.get_raw_data()))
