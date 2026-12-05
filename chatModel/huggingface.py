"""
Learning checkpoint:
Uses Hugging Face Inference API hosting instead of loading a model locally.

What it demonstrates:
- Reading an API token from environment variables
- Connecting LangChain to a Hugging Face-hosted repository
- Running a terminal chat loop

Revision note:
The model repository and account token must be available to the Hugging Face
Inference API. The boolean print helps confirm only whether a token was loaded,
not whether it is valid.
"""

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os

load_dotenv()

# Never print the token itself; printing only its loaded status is safer.
token = os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")

print("Token loaded:", bool(token))

# HuggingFaceEndpoint sends requests to the selected hosted model repository.
llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V4-Flash",
    huggingfacehub_api_token=token
)

model = ChatHuggingFace(llm=llm)

while True:
    input_text = input("You: ")
    if input_text.lower() == "exit":
        print("See you later!")
        break
    elif input_text.strip() != "":
        response = model.invoke(input_text)
        print("Chatbot:", response.content)
