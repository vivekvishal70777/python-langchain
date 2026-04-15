''' Part 1'''
import os
from langchain_core.runnables import RunnableLambda
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage,SystemMessage,AIMessage
load_dotenv()

OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
print
def format_prompt(var):
    return prompt.format(**var)

#template = """Describe {var1} in {word} words"""
template = """Answer  the following questions {questions} based on {var1}.
"""
prompt = PromptTemplate.from_template(template)
ll_model= "gpt-4"
llm= ChatOpenAI(model=ll_model,api_key=OPENAI_API_KEY,max_tokens=400,temperature=0.4)

response = llm.invoke([ SystemMessage(content="You are a helpful AI bot that assists a user in choosing the perfect book to read in one short sentence"),
        HumanMessage(content="I enjoy mystery novels, what should I read?")])
print(response)

response = llm.invoke(
[ SystemMessage(content="You are a helpful Book Assistant, you recommend people which book to read based on their taste"),
HumanMessage(content="I enjoy reading self help books,recommend one")
]
)
print(response)