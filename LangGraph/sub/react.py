from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_tavily import TavilySearch
from langchain_openai import ChatOpenAI
load_dotenv()


@tool
def triple(number:float)->float:
    """
    This Function is used for multiplying the float number passed to it.
    Args:
        number (float): the input argument to multiply by 3. 

    Returns:
        float: the trippled value by multiplying the input.
    """
    
    return 3.0*number

tools = [TavilySearch(max_results=1),triple]
# print(triple.invoke({"number":10}))

llm_with_tools = ChatOpenAI(model="gpt-5",temperature=0).bind_tools(tools)


# reponse = llm_with_tools.invoke([{"role":"user","content":"can you search for weather of san diego today .."}])