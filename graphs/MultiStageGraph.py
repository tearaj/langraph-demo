from langgraph.graph import StateGraph
from langgraph.graph.state import CompiledStateGraph

from state.AgentState import calculator_node, log_output, AgentState


class MultiStageGraph:
	compiled_graph: CompiledStateGraph[AgentState]

	def __init__(self):
		graph = StateGraph(AgentState)
		graph.add_node("calculator", calculator_node)
		graph.set_entry_point("calculator")
		graph.add_node("logger", log_output)
		graph.add_edge("calculator", "logger")
		graph.set_finish_point("calculator")
		self.compiled_graph = graph.compile()