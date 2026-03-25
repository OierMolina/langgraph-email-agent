from langgraph.graph import END, START, StateGraph

from src.email_agent.models import EmailAgentState
from src.email_agent.nodes import analyze_email_node


def build_email_graph():
    graph = StateGraph(EmailAgentState)
    graph.add_node("analyze_email", analyze_email_node)
    graph.add_edge(START, "analyze_email")
    graph.add_edge("analyze_email", END)
    return graph.compile()

