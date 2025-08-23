from graphs.ConditionalGraph import ConditionalGraph
from graphs.MultiStageGraph import MultiStageGraph
from state.AgentState import AgentState, Operation
from state.ConditionalAgentState import ConditionalAgentState


def main():
	multi_stage_graph = MultiStageGraph()
	conditional_graph = ConditionalGraph()
	res = multi_stage_graph.compiled_graph.invoke(AgentState(nums=[1, 2, 3, 4], operation=Operation.multiply))
	res2 = conditional_graph.compiled_graph.invoke(
		ConditionalAgentState(number1=5, number2=10, operation=Operation.add))
	print(res['output_str'])
	print(res2['result'])
	graph_image = multi_stage_graph.compiled_graph.get_graph().draw_mermaid_png()
	write_file(graph_image, "multi_stage_graph.png")
	graph_image2 = conditional_graph.compiled_graph.get_graph().draw_mermaid_png()
	write_file(graph_image2, "conditional_graph.png")


def write_file(graph_image, file_name):
	with open("graph_images/" + file_name, "wb") as fh:
		fh.write(graph_image)


if __name__ == "__main__":
	main()
