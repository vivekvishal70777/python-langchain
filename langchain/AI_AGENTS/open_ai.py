import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model = "gpt-4.1-mini",api_key= OPENAI_API_KEY)

invoke_llm = llm.invoke("Write a poem about sprituality")

print(invoke_llm.content)