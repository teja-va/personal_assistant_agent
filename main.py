from agent import Agent
from memory import MemoryManager
from registry import ToolRegistry
from tools.calculator_tool import CalculatorTool
from tools.time_tool import TimeTool
from tools.translate_tool import TranslateTool
from tools.read_file_tool import ReadFileTool


def build_agent() -> Agent:
    memory = MemoryManager()
    registry = ToolRegistry()

    registry.register(CalculatorTool())
    registry.register(TimeTool())
    registry.register(TranslateTool())
    registry.register(ReadFileTool())

    return Agent(memory=memory, registry=registry)


def main() -> None:
    print("Personal Assistant Agent")
    print("Type 'exit' to quit.\n")

    agent = build_agent()

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        answer = agent.process(user_input)
        print(f"Agent: {answer}\n")


if __name__ == "__main__":
    main()