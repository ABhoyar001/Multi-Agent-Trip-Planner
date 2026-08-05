import json
from pathlib import Path
from typing import Any, List

from app.repositories.base_repository import BaseRepository


class BaseService(BaseRepository):
    """
    Base service responsible for loading JSON datasets.
    """

    def __init__(self, filename: str):

        project_root = Path(__file__).resolve().parent.parent.parent

        filepath = project_root / "data" / filename

        if not filepath.exists():
            raise FileNotFoundError(
                f"Dataset not found: {filepath}"
            )

        with open(filepath, "r", encoding="utf-8") as file:
            self.data = json.load(file)

    # ----------------------------
    # Repository Methods
    # ----------------------------

    def get_all(self) -> List[Any]:
        return self.data

    def get_by_id(self, item_id: str):

        for item in self.data:

            if (
                item.get("city_id") == item_id
                or item.get("route_id") == item_id
                or item.get("schedule_id") == item_id
            ):
                return item

        return None

    def exists(self, item_id: str):

        return self.get_by_id(item_id) is not None

    def find(self, **kwargs):

        results = []

        for item in self.data:

            matched = True

            for key, value in kwargs.items():

                if item.get(key) != value:

                    matched = False
                    break

            if matched:
                results.append(item)

        return results

    def get_raw_data(self):

        return self.data
