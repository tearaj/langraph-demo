from graphs.ConditionalGraph import ConditionalGraph
from graphs.GuessingGameGraph import GuessingGameGraph
from graphs.LoopingGraph import LoopingGraph
from graphs.MultiStageGraph import MultiStageGraph
from state.AgentState import AgentState, Operation
from state.ConditionalAgentState import ConditionalAgentState
from state.GuessingGameState import GuessingGameState
from state.LoopingAgentState import LoopingAgentState


def main():
	multi_stage_graph = MultiStageGraph()
	conditional_graph = ConditionalGraph()
	looping_graph = LoopingGraph()
	guessing_game_graph = GuessingGameGraph()

	res = multi_stage_graph.compiled_graph.invoke(AgentState(nums=[1, 2, 3, 4], operation=Operation.multiply))
	res2 = conditional_graph.compiled_graph.invoke(
		ConditionalAgentState(number1=5, number2=10, operation=Operation.add))
	res3 = looping_graph.compiled_graph.invoke(LoopingAgentState(name="Jackie", counter=0))
	res4 = guessing_game_graph.compiled_graph.invoke(GuessingGameState(player_name="Jackie", num_to_guess=5))
	print(res['output_str'])
	print(res2['result'])
	print(res3['greeting_message'])
	print(res4)
	graph_image = multi_stage_graph.compiled_graph.get_graph().draw_mermaid_png()
	write_file(graph_image, "multi_stage_graph.png")
	graph_image2 = conditional_graph.compiled_graph.get_graph().draw_mermaid_png()
	write_file(graph_image2, "conditional_graph.png")
	graph_image3 = looping_graph.compiled_graph.get_graph().draw_mermaid_png()
	write_file(graph_image3, "looping_graph.png")
	graph_image4 = guessing_game_graph.compiled_graph.get_graph().draw_mermaid_png()
	write_file(graph_image4, "guessing_game_graph.png")

def write_file(graph_image, file_name):
	with open("graph_images/" + file_name, "wb") as fh:
		fh.write(graph_image)


if __name__ == "__main__":
	main()
