# Personal Assistant Agent with Gemini API

## Project Structure

```text
personal_assistant_agent/
│
├── main.py
├── agent.py
├── memory.py
├── registry.py
├── config.py
├── README.md
├── .gitignore
├── notes.txt
└── tools/
    ├── base_tool.py
    ├── calculator_tool.py
    ├── time_tool.py
    ├── translate_tool.py
    └── read_file_tool.py

## Sysyem Components
### Agent
The Agent class is the main controller of the application.
It sends the user request to Gemini, checks whether the model requests a function call, executes tools through the registry, and then asks Gemini to generate the final response.
### MemoryManager
The MemoryManager stores the conversation history for the current session.
This allows the agent to use previous messages as context.
### ToolRegistry
The ToolRegistry stores available tools and executes them dynamically by name.
This removes the need for large if-elif statements in the main agent logic.
### BaseTool
BaseTool is an abstract base class for all tools.
Every tool must implement a common interface, which makes the architecture easier to extend.
### Concrete Tools
The project includes four tools: CalculatorTool(ex. What is 2*2?), TimeTool(ex. What is current time?), TranslateTool(ex. Translate hello to ru), ReadFileTool(ex. Read file ./notes.txt)

## SOLID Principles applied

### Single Responsibility Principle (SRP)
Each class has one clear purpose:
- Agent handles orchestration
- MemoryManager handles memory
- ToolRegistry handles tool management
- each tool handles one specific action
### Open/Closed Principle (OCP)
New tools can be added by creating a new class that inherits from BaseTool and registering it in the registry.
The core Agent class does not need to be modified.

### Dependency Inversion Principle (DIP)
The system depends on abstractions (BaseTool) instead of concrete implementations.

## Conclusions
This project demonstrates how an AI agent can be implemented using a modular Software Engineering architecture.
The application combines natural language interaction, session memory, tool calling, and extensibility through design patterns and abstract interfaces.
The main result of the work is a functional CLI-based personal assistant that can use Gemini function calling and external tools in a structured and maintainable way.