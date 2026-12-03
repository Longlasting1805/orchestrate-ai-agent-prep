
from typing import Callable


class ToolRegistry:
    """Registers and retrieves tools available to the agent."""

    def __init__(self):
        self._tools: dict[str, Callable] = {}

    def register(self, function: Callable) -> None:
        """Register a callable as an available tool."""

        name = function.__name__

        if name in self._tools:
            raise ValueError(f"Tool already registered: {name}")

        self._tools[name] = function

    def get(self, name: str) -> Callable | None:
        """Retrieve a tool by its name."""
        return self._tools.get(name)

    def get_all(self) -> list[Callable]:
        """Return all registered tool functions."""
        return list(self._tools.values())

    def get_names(self) -> list[str]:
        """Return registered tool names."""
        return list(self._tools.keys())
