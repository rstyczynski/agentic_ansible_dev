import time
from typing import Callable, Dict, Any


class Tool:
	def __init__(self, name: str, description: str, func: Callable[[str], Any]):
		self.name = name
		self.description = description
		self.func = func

	def __call__(self, input_text: str) -> Any:
		return self.func(input_text)


def calculator(input_text: str) -> str:
	try:
		# Evaluate only simple arithmetic safely
		allowed_chars = set("0123456789+-*/(). ")
		if not set(input_text).issubset(allowed_chars):
			return "Error: unsupported characters"
		result = eval(input_text, {"__builtins__": {}}, {})
		return str(result)
	except Exception as exc:
		return f"Error: {exc}"


def echo(input_text: str) -> str:
	return input_text


class MiniAgent:
	def __init__(self, tools: Dict[str, Tool]):
		self.tools = tools

	def run_demo(self) -> None:
		print("=== Agentic Hello World Demo ===")
		goal = "Say hello and compute 2 + 2 using a tool."
		print(f"Goal: {goal}\n")

		# Thought 1
		print("Thought: I should greet the user first.")
		time.sleep(0.2)
		greeting = self.tools["echo"]("Hello from the agent!")
		print(f"Tool call: echo('Hello from the agent!') -> {greeting}")
		print(greeting)

		# Thought 2
		print("\nThought: Now I'll compute 2 + 2 using the calculator tool.")
		time.sleep(0.2)
		calc_input = "2 + 2"
		calc_result = self.tools["calculator"](calc_input)
		print(f"Tool call: calculator('{calc_input}') -> {calc_result}")

		# Final
		print("\nFinal Answer: 2 + 2 =", calc_result)
		print("=== Done ===")


def main() -> None:
	tools = {
		"calculator": Tool(
			name="calculator",
			description="Safely evaluate simple arithmetic expressions.",
			func=calculator,
		),
		"echo": Tool(
			name="echo",
			description="Return the input unchanged.",
			func=echo,
		),
	}

	agent = MiniAgent(tools)
	agent.run_demo()


if __name__ == "__main__":
	main()


