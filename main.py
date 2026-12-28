from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_ollama import ChatOllama 
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor

#import tools
from tools import search_tool, wiki_search_tool

from pathlib import Path

load_dotenv(Path(__file__).parent / "venv" / ".env")

#I'll use this class to parse the output of the LLM into a structured format
class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

llm2 = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
parser = PydanticOutputParser(pydantic_object= ResearchResponse)

#communicates requirements to the LLm before generation
prompt = ChatPromptTemplate.from_messages(
    [
        (   # Defines the agent's identity, responsibilities and behavioural instructions.  
            "system",
            """
            You are a research assistant that will help generate a research paper.
            Answer the user query and use necessary tools.
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,
        ),
        ("placeholder", "{chat_history}"), # chat_history provides previous conversation messages for context
        ("human", "{query}"), # query contains the user's current request
        ("placeholder", "{agent_scratchpad}"), # Contains intermediate tool calls and their results
    ]
).partial(format_instructions=parser.get_format_instructions())

tools =[search_tool, wiki_search_tool]
agent = create_tool_calling_agent(
    llm = llm2,
    prompt = prompt,
    tools=tools,
)

agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
chat_history = []

while True:
    query = input("What can I help you research? ")

    if query.strip().lower() in ("exit", "quit"):
        break

    raw_response = agent_executor.invoke({
        "query": query,
        "chat_history": chat_history,
    })

    answer = raw_response["output"][0]["text"]
    structured_response = parser.parse(answer)
    print(structured_response)

    chat_history.append(("human", query))
    chat_history.append(("ai", answer))