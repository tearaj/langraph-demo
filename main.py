from typing import Dict, TypedDict
from langgraph.graph import StateGraph

from state.AgentState import AgentState, greeting_node


def main():
	graph = StateGraph(AgentState)
	graph.add_node("greeter", greeting_node)
	graph.set_entry_point("greeter")
	graph.set_finish_point("greeter")
	app = graph.compile()
	res = app.invoke(AgentState(message="Jackabboy"))
	print(res)
	graph_image = app.get_graph().draw_mermaid_png()
	with open("graph.png", "wb") as fh:
		fh.write(graph_image)


if __name__ == "__main__":
	main()
