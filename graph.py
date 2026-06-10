import logging
from langgraph.graph import StateGraph, END
from models import AuditState
from nodes import extract_esg_metrics_node, evaluate_risk_node

logger = logging.getLogger(__name__)

def route_audit(state: AuditState):
    """
    LangGraph Conditional Edge: Evaluates the current state and decides the next route.
    If human review is flagged in the previous node, it redirects the flow.
    """
    if state.get("requires_human_review"):
        logger.warning("Routing to HUMAN REVIEW (Policy violation or High Risk).")
        return "human_review"
    
    logger.info("Routing to APPROVED. All ESG metrics are compliant.")
    return "approved"

# 1. StateGraph Initialization
workflow = StateGraph(AuditState)

# 2. Add Nodes (Our Agents/Functions)
workflow.add_node("extract", extract_esg_metrics_node)
workflow.add_node("evaluate", evaluate_risk_node)

# Dummy nodes to represent final states in our system
workflow.add_node("human_review", lambda state: {})
workflow.add_node("approved", lambda state: {})

# 3. Define the Flow (Edges)
workflow.set_entry_point("extract")
workflow.add_edge("extract", "evaluate")

# Conditional Edge: The "Brain" making the routing decision
workflow.add_conditional_edges(
    "evaluate",
    route_audit,
    {
        "human_review": "human_review",
        "approved": "approved"
    }
)

# End the graph after final destinations
workflow.add_edge("human_review", END)
workflow.add_edge("approved", END)

# 4. Compile the System
app = workflow.compile()

if __name__ == "__main__":
    print("\n" + "="*50)
    print("🚀 Compiling Enterprise ESG Auditor...")
    print("="*50)
    print("Graph successfully compiled! LangGraph Multi-Agent Architecture is ready for production.")
    print("="*50 + "\n")
