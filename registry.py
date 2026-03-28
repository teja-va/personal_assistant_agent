from typing import Dict, List
from tools.base_tool import BaseTool


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: Dict[str, BaseTool] = {}

    def register(self, tool: BaseTool) -> None:
        if tool.name in self._tools:
            raise ValueError(f"Tool '{tool.name}' is already registered")
        self._tools[tool.name] = tool

    def get_tool(self, name: str) -> BaseTool:
        if name not in self._tools:
            raise KeyError(f"Unknown tool: {name}")
        return self._tools[name]

    def get_declarations(self) -> List[dict]:
        return [tool.get_declaration() for tool in self._tools.values()]

    def execute(self, name: str, arguments: dict) -> dict:
        tool = self.get_tool(name)
        return tool.execute(arguments)