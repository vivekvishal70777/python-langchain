import os
from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from dotenv import load_dotenv
import langchain

load_dotenv()
'''
1. Load Documents
for pdf doc : pip install langchain-community pypdf
2. Chunk Documents

3. Create Embedding and Indexes

4. Store in Vector DB

5. Retrieve

'''
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
#Use for indexing the data



#Load Document
#########################################
from langchain_community.document_loaders import PyPDFLoader
file_path = "D:/learning2k25/ML/samplejava_1.pdf"
#D:/important codings/resume/Vivek_Vishal_Resume2023.pdf
#C:/Users/lenovo/Downloads/Resume_2.pdf
loader = PyPDFLoader(file_path)
docs = loader.load()
#print((docs[1]))

#Chunk/Split the document
##########################

from langchain_text_splitters import RecursiveCharacterTextSplitter
text_splitter = RecursiveCharacterTextSplitter(chunk_size=200 ) #add_start_index=True
all_splits = text_splitter.split_documents(docs)
#print(len(all_splits))
#print("split",all_splits)
all_context= "\n\n".join(doc.page_content for doc in all_splits)
#Create Embeddings
############################################

embeddings = OpenAIEmbeddings(model="text-embedding-3-large")


#Vector store, Using inmemory vector store of langchain
##########################################

from langchain_core.vectorstores import InMemoryVectorStore

vector_store = InMemoryVectorStore(embeddings)
vector_store.add_documents(documents=all_splits)


# Retrieve
############################

#retrieve = vector_store.similarity_search("What is object, give one example")
#print(retrieve) # This will retrieve the relevant data from vector store. text-embedding-3-large is great for semantic search
#####################################################


#Create an LLM with RAG
from langchain_core.prompts import ChatPromptTemplate
llm = ChatOpenAI(model="gpt-4.1-mini",api_key=OPENAI_API_KEY)
query = "Explain pair of dice program, write code"
retriever = vector_store.similarity_search(query)
context = "\n\n".join(doc.page_content for doc in retriever)
#print(context)

prompt=ChatPromptTemplate.from_template("Context: {context} \n Use information only from context provided to answer the query,do not use any external information if data is not available in context say Data is Missing. Query is {query} ").invoke({"context":context, "query": query})

invoke_llm = llm.invoke(prompt)
print(invoke_llm.content)
