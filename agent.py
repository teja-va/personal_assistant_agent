from google import genai
from google.genai import types

from config import get_api_key
from memory import MemoryManager
from registry import ToolRegistry


class Agent:
    def __init__(self, memory: MemoryManager, registry: ToolRegistry) -> None:
        self.memory = memory
        self.registry = registry
        self.client = genai.Client(api_key=get_api_key())
        self.model_name = "gemini-2.5-flash"

    def _build_prompt(self, user_message: str) -> str:
        history = "\n".join(self.memory.get_contents_for_llm())
        return f"""
You are a CLI personal assistant.
Answer directly if no tool is needed.
Use a tool if calculation, file reading, translation, or time lookup is needed.

Conversation history:
{history}

Current user message:
{user_message}
""".strip()

    def _extract_function_calls(self, response):
        calls = []
        candidates = getattr(response, "candidates", None) or []
        for candidate in candidates:
            content = getattr(candidate, "content", None)
            if not content:
                continue
            parts = getattr(content, "parts", None) or []
            for part in parts:
                function_call = getattr(part, "function_call", None)
                if function_call:
                    calls.append(function_call)
        return calls

    def process(self, user_message: str) -> str:
        self.memory.add_user_message(user_message)
        prompt = self._build_prompt(user_message)

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    tools=[types.Tool(function_declarations=self.registry.get_declarations())]
                ),
            )
        except Exception as exc:
            error_msg = f"Gemini API error: {exc}"
            self.memory.add_assistant_message(error_msg)
            return error_msg

        function_calls = self._extract_function_calls(response)

        if not function_calls:
            final_text = getattr(response, "text", "") or "No response generated."
            self.memory.add_assistant_message(final_text)
            return final_text

        tool_response_parts = []

        for call in function_calls:
            tool_name = call.name
            tool_args = dict(call.args) if getattr(call, "args", None) else {}

            try:
                result = self.registry.execute(tool_name, tool_args)
            except KeyError:
                result = {"status": "error", "message": f"Unknown tool: {tool_name}"}
            except Exception as exc:
                result = {"status": "error", "message": f"Tool execution failed: {exc}"}

            tool_response_parts.append(
                types.Part.from_function_response(
                    name=tool_name,
                    response=result
                )
            )

        try:
            follow_up_response = self.client.models.generate_content(
                model=self.model_name,
                contents=[
                    prompt,
                    response.candidates[0].content,
                    types.Content(role="tool", parts=tool_response_parts),
                ],
            )
            final_text = getattr(follow_up_response, "text", "") or "No final response generated."
        except Exception as exc:
            final_text = f"Gemini follow-up error: {exc}"

        self.memory.add_assistant_message(final_text)
        return final_text