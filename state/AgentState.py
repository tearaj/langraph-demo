from typing import TypedDict


class AgentState(TypedDict):
	message: str


def greeting_node(state: AgentState) -> AgentState:
	"""A simple node that adds a greeting message to the state."""
	state['message'] = "Hello, " + state['message'] + "!"
	return state
