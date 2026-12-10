# The core Components of langgraph

# Nodes -> simple python function but always has Graph State passed on as a input argument.
# edges -> Connect's nodes with one another for the flow to pass on to next node 
# Conditional Edges -> Similar to the Edge but has the ability to conditionally adjust the flow based on factors
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langgraph.graph import MessagesState,StateGraph,END
from nodes import tools_node,run_agent_reasoning

def can_continue(state:MessagesState):
    if state["messages"][LAST].tool_calls:
        return ACT
    return END

AGENT_REASON = "agent_reason" # used for the run_agent_reasoning node
ACT="act" #  used for the tool_node node
LAST = -1

flow = StateGraph(MessagesState)

flow.add_node(AGENT_REASON,run_agent_reasoning)
flow.set_entry_point(AGENT_REASON)
flow.add_node(ACT,tools_node)

flow.add_conditional_edges(AGENT_REASON,can_continue,{ACT:ACT,END:END})

flow.add_edge(ACT,AGENT_REASON)

compiled_flow = flow.compile()
compiled_flow.get_graph().draw_mermaid_png(output_file_path="graph_design.png")

def RunGraph(msg:str):
    response = compiled_flow.invoke({"messages":[HumanMessage(content=msg)]})
    return response["messages"][LAST].content

print(RunGraph("What is the Temperature in Chicago and triple it."))