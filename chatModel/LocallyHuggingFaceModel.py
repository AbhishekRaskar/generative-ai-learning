"""
Learning checkpoint:
Runs a small Hugging Face text-generation model locally with LangChain.

What it demonstrates:
- Downloading or loading a model through HuggingFacePipeline
- Using a chat wrapper around a pipeline
- Generating a response with a local machine-learning model

Revision note:
The first run may download the model and require enough RAM/disk space.
"""

from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

# HuggingFacePipeline wraps the Hugging Face transformers pipeline for LangChain.
llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    pipeline_kwargs=dict(
        # Limit the number of newly generated tokens.
        max_new_tokens=512,
        # Deterministic output: repeated runs should return the same result.
        do_sample=False,
        # Reduce repeated words or phrases in the generated answer.
        repetition_penalty=1.03,
    ),
)

# ChatHuggingFace provides a chat-style LangChain interface for the pipeline.
chat_model = ChatHuggingFace(llm=llm)

response = chat_model.invoke("What is the capital of France?")

print(response.content)