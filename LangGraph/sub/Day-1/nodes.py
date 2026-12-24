from langgraph.graph import MessagesState
from dotenv import load_dotenv
from langgraph.prebuilt import ToolNode
from react import llm_with_tools,tools

load_dotenv()

SYSTEM_PROMPT = "You are a helpfull assistant ,who has access to tools to answer questions that user asked for."

def run_agent_reasoning(state:MessagesState)->MessagesState:
    response = llm_with_tools.invoke([{"role":"system","content":SYSTEM_PROMPT},*state["messages"]])
    return {"messages" : [response]}

tools_node = ToolNode(tools)