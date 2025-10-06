import os
from dotenv import load_dotenv
from langchain_openai import OpenAI
from langchain.prompts import PromptTemplate

# Load environment variables
load_dotenv()

# Step 1: Define the prompt template
prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain the concept of {topic} in simple terms."
)

# Step 2: Initialize the LLM
llm = OpenAI(temperature=0.7)

# Step 3: Create the chain using modern syntax
chain = prompt | llm

# Step 4: Run the chain using invoke
response = chain.invoke({"topic": "blockchain"})
print(response)
