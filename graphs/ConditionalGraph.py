from langgraph.constants import START, END
from langgraph.graph.state import CompiledStateGraph, StateGraph

from state.ConditionalAgentState import ConditionalAgentState, decide_next_node, add_node, multiply_node


class ConditionalGraph:
	compiled_graph: CompiledStateGraph[ConditionalAgentState]

	def __init__(self):
		graph = StateGraph(ConditionalAgentState)
		graph.add_node("multiply_node", multiply_node)
		graph.add_node("add_node", add_node)
		graph.add_node("router", lambda state: state)
		graph.add_edge(START, "router")
		graph.add_conditional_edges("router", decide_next_node,
																{
																	# response from decide_next_node maps to node names
																	"addition_operation": "add_node",
																	"multiply_operation": "multiply_node",
																})

		graph.add_edge("add_node", END)
		graph.add_edge("multiply_node", END)
		self.compiled_graph = graph.compile()
