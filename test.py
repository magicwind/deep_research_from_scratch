from dotenv import load_dotenv
from utils import format_messages
from langchain_core.messages import HumanMessage

load_dotenv()

from deep_research_from_scratch.research_agent_scope import deep_researcher_builder
from langgraph.checkpoint.memory import InMemorySaver


checkpointer = InMemorySaver()
scope = deep_researcher_builder.compile(checkpointer=checkpointer)

thread = {"configurable": {"thread_id": "1"}}
result = scope.invoke({"messages": [HumanMessage(content="I want to research the best coffee shops in San Francisco.")]}, config=thread)
format_messages(result['messages'])
print(result)

result = scope.invoke({"messages": [HumanMessage(content="Let's examine coffee quality to assess the best coffee shops in San Francisco.")]}, config=thread)
format_messages(result['messages'])

result = scope.invoke({"messages": [HumanMessage(content="aspects of coffee quality: bean freshness/origin, roast profile. I'm interested in shops that roast their bean on-site.")]}, config=thread)

format_messages(result['messages'])


print(result["research_brief"])