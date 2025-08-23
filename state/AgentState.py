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
	result: Optional[int]


def calculator_node(state: AgentState) -> AgentState:
	"""A simple node that performs simple calculations."""
	if state.operation == Operation.add:
		state.result = sum(state.nums)
	elif state.operation == Operation.multiply:
		state.result = reduce(lambda x, y: x * y, state['nums'])
	else:
		raise ValueError(f"Unknown operation: {state.operation}")
	return state
