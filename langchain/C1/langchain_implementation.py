''' Part 1'''
import os
from langchain_core.runnables import RunnableLambda
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
def format_prompt(var):
    return prompt.format(**var)

template = """Describe {var1} in {word} words"""
prompt = PromptTemplate.from_template(template)
ll_model= "gpt-4"
llm= ChatOpenAI(model=ll_model,api_key=OPENAI_API_KEY,max_tokens=400,temperature=0.4)

def llmchain1():
    chain = (RunnableLambda(format_prompt)
             | llm
             | StrOutputParser()
             )
    invoke_model= chain.invoke({"var1":"dog", "word":"200"})
    print(invoke_model)

llmchain1()


