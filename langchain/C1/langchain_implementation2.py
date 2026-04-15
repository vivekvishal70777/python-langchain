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

#template = """Describe {var1} in {word} words"""
template = """Answer  the following questions {questions} based on {var1}.
"""
prompt = PromptTemplate.from_template(template)
ll_model= "gpt-4"
llm= ChatOpenAI(model=ll_model,api_key=OPENAI_API_KEY,max_tokens=400,temperature=0.4)

def llmchain1():
    content= '''Jamshedpur is famous for being India's first planned industrial city, often called the "Steel City of India," due to the presence of the country's first integrated steel plant, Tata Steel. It is a major industrial center known for its steel production and for being founded by Jamsetji Tata in 1907. The city is also known for its planned layout, 
    its blend of industrial and natural beauty, 
    and its clean environment'''
    questions_list = '''
        1. Which city is known as Steel City?'''
    chain = (RunnableLambda(format_prompt)
             | llm
             | StrOutputParser()
             )
    invoke_model= chain.invoke({"questions": questions_list,"var1":content})
    print(invoke_model)

llmchain1()
