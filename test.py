"""
Learning checkpoint:
This small file verifies that the LangChain package is installed and prints
the installed LangChain version.

What it teaches:
- Importing an installed Python package
- Checking the package/runtime setup before building an AI application
"""

import langchain

# Running this prints the package version, useful for setup and debugging.
print("LangChain version:", langchain.__version__)