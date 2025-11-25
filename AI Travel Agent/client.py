from langchain_openai import ChatOpenAI
from tavily import TavilyClient
import os
from dotenv import load_dotenv
load_dotenv()


# print(os.getenv("OpenRouterKey"))
# print(os.getenv("TavilyKey"))

llm = ChatOpenAI(
  api_key=os.getenv("OpenRouterKey"),
  base_url="https://openrouter.ai/api/v1",
  model="nvidia/nemotron-nano-12b-v2-vl:free",
  streaming=True
)


tavily_client = TavilyClient(api_key=os.getenv("TavilyKey"))
