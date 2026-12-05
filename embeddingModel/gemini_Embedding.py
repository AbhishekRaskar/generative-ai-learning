"""
Learning checkpoint:
Converts text into a numeric embedding vector with Google's Gemini embeddings API.

What it demonstrates:
- Loading API credentials
- Selecting an embedding model
- Embedding a text query
- Inspecting only the beginning of the returned vector

Revision note:
An embedding represents text as numbers, so semantically similar text generally
has vectors that are closer to one another than unrelated text.
"""

from langchain_google_genai import GoogleGenerativeAIEmbeddings

from dotenv import load_dotenv
load_dotenv()

# This object represents the hosted embedding model used for text conversion.
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview")

# embed_query() converts one query string into a list of floating-point numbers.
result = embeddings.embed_query("What is the meaning of life?")

# Printing a slice keeps the console output small; it is not the complete vector.
print(result[:7])