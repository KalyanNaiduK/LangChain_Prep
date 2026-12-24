from typing import Sequence,List

from dotenv import load_dotenv
load_dotenv()

from langchain_core.messages import BaseMessage,HumanMessage
from langgraph.graph import END,StateGraph,MessageGraph,MessagesState

from chain import reflection_chain,generation_chain

REFLECT = "reflect"
GENERATE = "generate"

def generation_node(state:MessagesState):
    response = generation_chain.invoke({"messages":state["messages"]})
    return {"messages":[response]}

def reflection_node(state:MessagesState):
    # statezzzz = state["messages"][-1]
    response = reflection_chain.invoke({"messages":state["messages"]})
    return {"messages":[HumanMessage(content=response.content)]}


graph_builder = StateGraph(MessagesState)

graph_builder.add_node(GENERATE,generation_node)
graph_builder.add_node(REFLECT,reflection_node)
graph_builder.set_entry_point(GENERATE)
def should_contine(state):
    if len(state["messages"])>6:
        return END
    with open("state_history.txt","w") as f:
        f.write("________STATE START _________\n")
        f.write(str(state["messages"]))
        f.write("________STATE END _________\n")
    print(f"{len(state["messages"])} ******")
    return REFLECT

graph_builder.add_conditional_edges(GENERATE,should_contine,{END:END,REFLECT:REFLECT})
graph_builder.add_edge(REFLECT,GENERATE)

compiled_graph = graph_builder.compile()
compiled_graph.get_graph().draw_mermaid_png(output_file_path="reflect_gen_design.png")

inputs =HumanMessage(content="""Make this tweet better:"
@LangChainAI
- newly Tool Calling feature is seriously underrated.
After a long wait, it's here- making the implementation of agents across different models with function call
Made a video covering their newest blog post
""")

response = compiled_graph.invoke({"messages":[inputs]})

# print(response["messages"][-1].content)
