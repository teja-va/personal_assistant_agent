from typing import Any, Dict
from tools.base_tool import BaseTool


class CalculatorTool(BaseTool):
    @property
    def name(self) -> str:
        return "calculator"

    def get_declaration(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": "Calculate a basic arithmetic expression",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Arithmetic expression like (2+3)*4"
                    }
                },
                "required": ["expression"]
            }
        }

    def execute(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        expression = arguments.get("expression")

        if not expression or not isinstance(expression, str):
            return {"status": "error", "message": "Invalid expression"}

        allowed_chars = set("0123456789+-*/(). %")
        if not set(expression).issubset(allowed_chars):
            return {"status": "error", "message": "Expression contains invalid characters"}

        try:
            result = eval(expression, {"__builtins__": {}}, {})
            return {"status": "success", "result": result}
        except Exception as exc:
            return {"status": "error", "message": str(exc)}