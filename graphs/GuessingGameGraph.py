from langchain_core.runnables.graph import Graph
from langgraph.constants import END
from langgraph.graph.state import CompiledStateGraph, StateGraph

from state.GuessingGameState import GuessingGameState, initialize_game_node, make_guess_node, hint_node, can_continue


class GuessingGameGraph:
	compiled_graph: CompiledStateGraph[GuessingGameState]

	def __init__(self):
		graph = StateGraph(GuessingGameState)

		graph.add_node("start_game_node", initialize_game_node)
		graph.add_node("make_guess", make_guess_node)
		graph.add_node("provide_hint", hint_node)

		graph.set_entry_point("start_game_node")
		graph.add_edge("start_game_node", "make_guess")
		graph.add_edge("make_guess", "provide_hint")
		graph.add_conditional_edges("provide_hint", can_continue, {
			"continue": "make_guess",
			"exit": END,
		})

		self.compiled_graph = graph.compile()
