from langgraph.graph import StateGraph

from state.AgentState import AgentState, calculator_node, Operation


def main():
	graph = StateGraph(AgentState)
	graph.add_node("calculator", calculator_node)
	graph.set_entry_point("calculator")
	graph.set_finish_point("calculator")
	app = graph.compile()
	res = app.invoke(AgentState(nums=[1, 2, 3, 4], operation=Operation.add, result=None))
	print(res['result'])
	graph_image = app.get_graph().draw_mermaid_png()
	with open("graph.png", "wb") as fh:
		fh.write(graph_image)


if __name__ == "__main__":
	main()
