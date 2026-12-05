"""
Learning checkpoint:
This terminal chatbot uses Groq's hosted OpenAI-compatible model via LangChain.

What it demonstrates:
- Loading provider credentials with dotenv
- Initializing a ChatGroq model
- Using a while loop for repeated user prompts
- Filtering blank input and handling "exit"
"""

import dotenv
import os
dotenv.load_dotenv()

# chat model import init_chat_model
# from langchain.chat_models import init_chat_model

# model class import
from langchain_groq import ChatGroq

# ChatGroq is the provider-specific LangChain wrapper used here.
model = ChatGroq(model="openai/gpt-oss-120b")

while True:
    input_text = input("You: ")
    if input_text.lower() == "exit":
        print("See you later!")
        break
    elif input_text.strip() != "":
        response = model.invoke(input_text)
        print("Chatbot:", response.content)