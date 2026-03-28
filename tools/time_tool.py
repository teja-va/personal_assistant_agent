from datetime import datetime, timezone
from typing import Any, Dict
from tools.base_tool import BaseTool


class TimeTool(BaseTool):
    @property
    def name(self) -> str:
        return "get_current_time"

    def get_declaration(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": "Get current UTC time",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }

    def execute(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        now_utc = datetime.now(timezone.utc).isoformat()
        return {"status": "success", "utc_time": now_utc}