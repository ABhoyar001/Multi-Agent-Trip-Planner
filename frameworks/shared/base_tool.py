from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseTool(ABC):
    """
    Base class for all shared tools.

    Every tool should inherit from this class so that
    Google ADK, CrewAI, AutoGen and MCP all interact
    with tools in a consistent manner.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """Unique tool name."""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Human-readable description."""
        pass

    @abstractmethod
    def execute(self, **kwargs) -> Any:
        """
        Execute the tool.

        Returns:
            Any
        """
        pass

    def metadata(self) -> Dict[str, str]:
        """
        Common metadata used by every framework.
        """

        return {
            "name": self.name,
            "description": self.description,
        }
