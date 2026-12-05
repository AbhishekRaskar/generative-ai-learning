"""
Learning checkpoint:
An interactive terminal chat using Google's Gemini model through LangChain.

What it demonstrates:
- Loading a GEMINI API key from environment variables
- Initializing ChatGoogleGenerativeAI
- Sending a prompt and reading response.content

Revision note:
Each input is independent in this version. Conversation history is introduced
in Chatbot.py and the Streamlit UI example.
"""

from dotenv import load_dotenv
import os


# model class import
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()
# print("GEMINI_API_KEY:", os.getenv("GEMINI_API_KEY"))

# ChatGoogleGenerativeAI sends prompts to Google's Gemini chat API.
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

while True:
    # print("Model initialized:", model)
    text = input("You : ")
    if text.lower() == "exit":
        print("See you later!")
        break
    elif text.strip() != "":
        response = model.invoke(text)
        print("Chatbot : ", response.content)