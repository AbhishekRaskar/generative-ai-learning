"""
Learning checkpoint:
An interactive Mistral terminal chat using the LangChain ChatMistralAI wrapper.

What it demonstrates:
- Loading environment variables
- Initializing a Mistral model
- Reading terminal input
- Sending a prompt with model.invoke()

Revision note:
This version sends each prompt independently. It does not retain prior chat
messages unless the program explicitly creates and updates a message history.
"""

from langchain_mistralai import ChatMistralAI

from dotenv import load_dotenv
load_dotenv()   

# The model name can later be changed to try another Mistral model.
model = ChatMistralAI(model="mistral-medium-3-5")

# Keep accepting messages until the user types "exit".
while True:
    text = input("You : ")
    result = model.invoke(text)
    if (text.strip() == "exit"):
        print("See you later..!")
        break
    elif (text.strip() != ""):    
        print(f"Assistant : {result.content}")