from typing import List
import random

from pydantic import BaseModel


class LoopingAgentState(BaseModel):
	name: str
	number: List[int] = []
	counter: int
	greeting_message: str | None = None


def greeting_node(state: LoopingAgentState) -> LoopingAgentState:
	"""A simple node that greets the user."""
	state.greeting_message = f"Hello, {state.name}!"
	state.counter = 0
	return state


def random_node(state: LoopingAgentState) -> LoopingAgentState:
	"""A simple node that adds a random number to the list."""
	state.number.append(random.randint(1, 100))
	state.counter += 1
	return state


def should_continue(state: LoopingAgentState) -> str:
	"""Decides whether to continue looping based on the counter."""
	if state.counter < 5:
		print("Looping: ", state.counter)
		return "loop"
	else:
		return "exit"

def exit_node(state: LoopingAgentState) -> LoopingAgentState:
	"""A simple node that exits the loop."""
	print("Exiting loop after 5 iterations.")
	print("final result: ", state)
	return state