from typing import Dict, TypedDict
from langgraph.graph import StateGraph

from state.AgentState import AgentState, compliment_node


def main():
	graph = StateGraph(AgentState)
	graph.add_node("complimenter", compliment_node)
	graph.set_entry_point("complimenter")
	graph.set_finish_point("complimenter")
	app = graph.compile()
	res = app.invoke(AgentState(name="Jackabboy"))
	print(res['message'])
	graph_image = app.get_graph().draw_mermaid_png()
	with open("graph.png", "wb") as fh:
		fh.write(graph_image)


if __name__ == "__main__":
	main()
