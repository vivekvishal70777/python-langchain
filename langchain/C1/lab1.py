''' Master Prompt Engineering and LangChain PromptTemplates'''

#
import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")


def llm_model(prompt,params=None):
    ll_model= "gpt-4"

    generate_llm = ChatOpenAI(model=ll_model,api_key=OPENAI_API_KEY,max_tokens=1256, temperature=0.5)
    response=generate_llm.invoke(prompt)
    print(response.content)



#zero shot prompt
prompt=""" classify the following statement as true or false :
'The Eiffel Tower is located in India.'
Answer:
"""
llm_model(prompt)
##############################################

# One shot prompt
'''This type of prompting provides the model with single example of the task before asking it to perform a similar task'''



prompt = """Here is an example for translating a sentence from English to French
        English: "How is weather today?
        French : "Comment est le temps aujourd'hui?"
        
        Now, Translate the following sentence from English to French:
        
        English: "My name is vivek, I am an engineer?"
"""
#llm_model(prompt)

##############################


prompt ="""
Here is an example of a formal email requesting information:
Subject: Tracking order

Hi Team, 

I am Vivek, I bought a shirt from myntra, order id 678594. I am not able to track 
order, Please provide the location of my order and how will will take to be delivered.

Please provide the contact details of delivery agent.

Regards,
Vivek Vishal

---

Now, please write a formal mail to a CEO of DEliotte India seeking Director position


"""

#llm_model(prompt)



'''
Few short prompt extends one shot approach by providing multiple examples (generally 2-5) before
asking the model to perform the task
'''

prompt ='''
Here are few examples of classifying emotions in statements:

  Statement: 'I just won my first marathon!'
            Emotion: Joy
            
            Statement: 'I can't believe I lost my keys again.'
            Emotion: Frustration
            
            Statement: 'My best friend is moving to another country.'
            Emotion: Sadness
            
            Now, classify the emotion in the following statement:
            Statement: 'That driving was so amazing in hilly areas.’
'''

#llm_model(prompt)




'''
Chain of though(CoT) encourages model to break down the complex problem into step by step before arriving at final answer
'''

prompt= ''' Consider the problem
Two trains running in opposite directions cross a man standing on the platform in 27 seconds and 17 seconds respectively 
and they cross each other in 23 seconds. The ratio of their speeds is:

Break down each step and provide the answer
'''

#llm_model(prompt)

'''
Self-consistency is an advanced technique in which the model generates multiple independent solutions or answers to the same problem, 
then evaluates these different approaches to determine the most consistent or reliable result
'''

prompt = '''
Vincent has a paper route. Each morning, he delivers 37 newspapers to customers in his neighborhood. It takes Vincent 50 minutes to deliver all the papers. If Vincent is sick or has other plans, 
his friend Thomas, who lives on the same street, will sometimes deliver the papers for him

Provide 3 independent calculations, then determine the most consistent result
'''

llm_model(prompt)
