from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from utils import format_messages
from langchain_core.messages import HumanMessage
import os

load_dotenv()
# openai/gpt-4.1 deepseek/deepseek-chat-v3.1
llm = ChatOpenAI(model="openai/gpt-4.1", api_key=os.getenv("OPENROUTER_API_KEY"), base_url="https://openrouter.ai/api/v1")

print(llm.invoke("Hello, who are you?"))

