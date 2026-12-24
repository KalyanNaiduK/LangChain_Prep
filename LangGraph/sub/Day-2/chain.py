from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

reflection_prompt = ChatPromptTemplate.from_messages(
    [
        ("system","""your are a viral twitter in incluencer grading a tweet,generate critique and recomendations
         for the user, Always provide detailed recomendations including requests for length , virality and style etc.."""),
        MessagesPlaceholder("messages")
        ]
    )

generation_prompt = ChatPromptTemplate.from_messages(
    [
        ("system","Your are a twitter techie influencer tasked with writing excellent twitter posts"
         "generate the bect twitter post for the users request"
         "If the user provides critiques or recomendations respond with a revised version of your previous attempt"),
        MessagesPlaceholder("messages")
    ]
)

def printter(msg):
    print(msg)
    return msg

llm = ChatOpenAI(model="gpt-5.5")

reflection_chain =  reflection_prompt |llm
generation_chain =  generation_prompt|llm