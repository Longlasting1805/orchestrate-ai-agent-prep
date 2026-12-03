
import inspect
import logging

from agent.registry import ToolRegistry

logger = logging.getLogger(__name__)


class ToolExecutor:
    """Validates and executes registered tools."""

    def __init__(self, registry: ToolRegistry):
        self.registry = registry

    def execute(self, tool_name: str, arguments: dict) -> str:
        function = self.registry.get(tool_name)

        if function is None:
            logger.warning("Blocked unregistered tool: %s", tool_name)
            raise ValueError(f"Tool not allowed: {tool_name}")

        if not isinstance(arguments, dict):
            raise ValueError("Tool arguments must be a dictionary.")

        signature = inspect.signature(function)

        try:
            signature.bind(**arguments)
        except TypeError as exc:
            raise ValueError(f"Invalid tool arguments: {exc}") from exc

        logger.info("Executing tool: %s", tool_name)

        try:
            result = function(**arguments)

        except ValueError:
            # Preserve expected validation errors from the tool.
            raise

        except Exception:
            # Handle unexpected failures without exposing internal details.
            logger.exception("Tool execution failed: %s", tool_name)
            raise RuntimeError(
                f"Tool '{tool_name}' failed during execution."
            ) from None

        logger.info("Tool completed: %s", tool_name)

        return str(result)
