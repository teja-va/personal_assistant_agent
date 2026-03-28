class MemoryManager:
    def __init__(self) -> None:
        self._history = []

    def add_user_message(self, message: str) -> None:
        self._history.append({"role": "user", "text": message})

    def add_assistant_message(self, message: str) -> None:
        self._history.append({"role": "assistant", "text": message})

    def get_contents_for_llm(self) -> list[str]:
        formatted = []
        for item in self._history:
            formatted.append(f"{item['role'].upper()}: {item['text']}")
        return formatted

    def clear(self) -> None:
        self._history.clear()