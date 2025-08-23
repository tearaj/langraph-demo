from typing import TypedDict, Optional


class AgentState(TypedDict):
	message: str
	name: str

def compliment_node(state: AgentState) -> AgentState:
	"""A simple node that adds a compliment to the state."""
	state['message'] = " You look great today, " + state['name'] + "!"
	return state
