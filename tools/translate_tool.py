from typing import Any, Dict
from tools.base_tool import BaseTool


class TranslateTool(BaseTool):
    _dictionary = {
        ("hello", "ru"): "привет",
        ("goodbye", "ru"): "до свидания",
        ("cat", "ru"): "кот",
        ("dog", "ru"): "собака",
        ("привет", "en"): "hello",
        ("кот", "en"): "cat",
    }

    @property
    def name(self) -> str:
        return "translate_word"

    def get_declaration(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": "Translate a single word",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "Word to translate"
                    },
                    "target_language": {
                        "type": "string",
                        "description": "Target language code, for example ru or en"
                    }
                },
                "required": ["text", "target_language"]
            }
        }

    def execute(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        text = arguments.get("text")
        target_language = arguments.get("target_language")

        if not isinstance(text, str) or not isinstance(target_language, str):
            return {"status": "error", "message": "Invalid arguments"}

        key = (text.strip().lower(), target_language.strip().lower())
        translation = self._dictionary.get(key)

        if translation is None:
            return {"status": "error", "message": "Translation not found"}

        return {"status": "success", "translation": translation}