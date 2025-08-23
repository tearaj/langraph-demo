from enum import Enum
from functools import reduce
from typing import TypedDict, Optional, Literal

from pydantic import BaseModel


class Operation(str, Enum):
	add = "add"
	multiply = "multiply"


class AgentState(BaseModel):
	nums: list[int]
	operation: Operation
	result_int: Optional[int] = None
	output_str: Optional[str] = None


def calculator_node(state: AgentState) -> AgentState:
	"""A simple node that performs simple calculations."""
	if state.operation == Operation.add:
		state.result_int = sum(state.nums)
	elif state.operation == Operation.multiply:
		state.result_int = reduce(lambda x, y: x * y, state.nums)
	else:
		raise ValueError(f"Unknown operation: {state.operation}")
	return state

def log_output(state: AgentState) -> AgentState:
	"""A simple node that prettifies the output."""
	if state.result_int is not None:
		state.output_str = f"The result is: {state.result_int}"
	return state