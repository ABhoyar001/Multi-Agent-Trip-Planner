from abc import ABC, abstractmethod
from typing import Any, List


class BaseRepository(ABC):
    """
    Base repository interface.
    Every service in the application follows this contract.
    """

    @abstractmethod
    def get_all(self) -> List[Any]:
        pass

    @abstractmethod
    def get_by_id(self, item_id: str):
        pass

    @abstractmethod
    def exists(self, item_id: str) -> bool:
        pass

    @abstractmethod
    def find(self, **kwargs):
        pass
