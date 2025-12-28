# my_first_agent.py
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langchain.agents import create_agent
from langchain.memory import ConversationBufferMemory
# Add more tools
from langchain_community.tools import WikipediaQueryRun
# → Browse Wikipedia, read files, send emails, etc.

memory = ConversationBufferMemory()

# 1. Pick your brain (local & free)
llm = ChatOllama(
    model="llama3.1:8b",
    temperature=0.3,
)

# 2. Give it tools (superpowers)

@tool
def web_search(query: str) -> str:
    """Search the web using DuckDuckGo"""
    from langchain_community.tools import DuckDuckGoSearchRun
    searcher = DuckDuckGoSearchRun()
    return searcher.run(query)

@tool
def write_to_file(filename: str, content: str) -> str:
    """Write content to a file"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Successfully wrote to {filename}"

@tool
def calculate(expression: str) -> str:
    """Evaluate a math expression"""
    try:
        return str(eval(expression))
    except:
        return "Invalid math expression"

# List of tools the agent can use
tools = [web_search, write_to_file, calculate]

# 3. Build the agent with the new LangChain API
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a helpful assistant with access to tools for web search, file writing, and math calculations."
)

# 4. Ask it to do something real
print("Agent is ready! Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    
    response = agent.invoke({
        "messages": [HumanMessage(content=user_input)]
    })
    
    # Extract the final message content
    last_message = response["messages"][-1]
    print("\nAgent:", last_message.content)
    print("-" * 60)