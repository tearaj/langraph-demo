from pydantic import BaseModel

from enums.Operation import Operation


class ConditionalAgentState(BaseModel):
	number1: int
	number2: int
	operation: Operation
	result: int | None = None


def decide_next_node(state: ConditionalAgentState) -> str:
	"""Decides the next node based on the operation."""
	if state.operation == Operation.add:
		return "addition_operation"
	elif state.operation == Operation.multiply:
		return "multiply_operation"
	else:
		raise ValueError(f"Unknown operation: {state.operation}")

def add_node(state: ConditionalAgentState) -> ConditionalAgentState:
	"""A node that adds two numbers."""
	print("Running add")
	state.result = state.number1 + state.number2
	return state

def multiply_node(state: ConditionalAgentState) -> ConditionalAgentState:
	"""A node that multiplies two numbers."""
	print("Running multiply")
	state.result = state.number1 * state.number2
	return state