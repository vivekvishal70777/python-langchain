import os
import streamlit as st
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
llm= ChatOpenAI(model= "gpt-4o",api_key=OPENAI_API_KEY)

'''st.title("Ask Anything Sabita")
question=st.text_input("Enter the question")
if question:
    response=llm.invoke(question)
    st.write(response.content)'''
response=llm.invoke("How is phusro in jharkhand, why is it famous for")
print(response.content)


