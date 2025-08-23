from langgraph.constants import END
from langgraph.graph.state import CompiledStateGraph, StateGraph

from state.LoopingAgentState import LoopingAgentState, greeting_node, should_continue, random_node, exit_node


class LoopingGraph:
	compiled_graph: CompiledStateGraph[LoopingAgentState]

	def __init__(self):
		graph = StateGraph(LoopingAgentState)
		graph.add_node("greeting_node", greeting_node)
		graph.add_node("random_node", random_node)
		# graph.add_node(END, exit_node)
		graph.add_edge("greeting_node", "random_node")
		graph.add_conditional_edges("random_node", should_continue, {
			"loop": "random_node",
			"exit": END,  # In a real scenario, you might want to direct this to an end node or another processing node.
		})
		graph.set_entry_point("greeting_node")
		self.compiled_graph = graph.compile()
