"""
Learning checkpoint:
A terminal chat that remembers conversation history during the running script.

What it demonstrates:
- SystemMessage: defines the assistant's behavior
- HumanMessage: represents each user prompt
- AIMessage: represents each model response
- Appending messages to a shared history before calling the model

Revision note:
History is stored only in memory. It disappears when the script stops.
"""

from dotenv import load_dotenv
load_dotenv()
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

model = ChatMistralAI(model="mistral-small-2603")

# The first message gives the model a role or behavior to follow.
history = [
    SystemMessage(content="You are a funny assistant that responds in a humorous way to the user."),
]
while True:
    text = input("You : ")
    history.append(HumanMessage(content=text))
    result = model.invoke(history)
    history.append(AIMessage(content=result.content))
    if (text.strip() == "exit"):
        print("See you later..!")
        break
    elif (text.strip() != ""):    
        print(f"Assistant : {result.content}")

print("Conversation history:", history)        