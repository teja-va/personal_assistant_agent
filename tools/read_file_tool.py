from pathlib import Path
from typing import Any, Dict
from tools.base_tool import BaseTool


class ReadFileTool(BaseTool):
    @property
    def name(self) -> str:
        return "read_local_file"

    def get_declaration(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": "Read a local text file",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "Path to a local text file"
                    }
                },
                "required": ["file_path"]
            }
        }

    def execute(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        file_path = arguments.get("file_path")

        if not isinstance(file_path, str):
            return {"status": "error", "message": "Invalid file_path"}

        try:
            path = Path(file_path).expanduser().resolve()

            if not path.exists():
                return {"status": "error", "message": f"File does not exist: {path}"}

            if not path.is_file():
                return {"status": "error", "message": f"Path is not a file: {path}"}

            content = path.read_text(encoding="utf-8")
            return {
                "status": "success",
                "file_path": str(path),
                "content": content[:4000]
            }
        except UnicodeDecodeError:
            return {"status": "error", "message": "File is not UTF-8 text"}
        except Exception as exc:
            return {"status": "error", "message": str(exc)}