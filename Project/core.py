"""
Learning checkpoint:
This is the simplest Mistral chat loop in the repository.

What it demonstrates:
- Loading API credentials from a local .env file
- Creating a LangChain chat model
- Sending repeated prompts to a hosted Mistral model
- Ending the loop with "exit" or "quit"

Revision note:
The provider credentials must exist in the environment before this script runs.
"""

from dotenv import load_dotenv

# load_dotenv() searches for a .env file and exposes its values as environment variables.
load_dotenv()

from langchain_mistralai import ChatMistralAI

# ChatMistralAI is the LangChain wrapper that sends prompts to Mistral.
model = ChatMistralAI(model="mistral-small-2603")

# This while loop keeps a terminal conversation running until the user exits.
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break

    # model.invoke() sends one prompt and receives one generated response.
    result = model.invoke(user_input)
    print(f"Assistant: {result.content}")
