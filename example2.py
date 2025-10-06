import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.memory import ConversationBufferMemory
from langchain.schema import HumanMessage, AIMessage

# Load environment variables
load_dotenv()

def chat_with_memory_example():
    """
    Example of a conversational AI with memory using LangChain
    This example maintains conversation history and context
    """
    
    # Step 1: Initialize the Chat LLM (using ChatOpenAI for conversation)
    llm = ChatOpenAI(temperature=0.7, model="gpt-3.5-turbo")
    
    # Step 2: Create a conversation prompt template
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful AI assistant. You remember our conversation and can refer back to previous messages."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])
    
    # Step 3: Initialize memory to store conversation history
    memory = ConversationBufferMemory(return_messages=True)
    
    # Step 4: Create the conversation chain
    chain = prompt | llm
    
    print("🤖 Conversational AI with Memory")
    print("Type 'quit' to exit\n")
    
    while True:
        # Get user input
        user_input = input("You: ")
        if user_input.lower() == 'quit':
            break
        
        # Get conversation history from memory
        history = memory.chat_memory.messages
        
        # Invoke the chain with input and history
        response = chain.invoke({
            "input": user_input,
            "history": history
        })
        
        print(f"AI: {response.content}\n")
        
        # Save the conversation to memory
        memory.chat_memory.add_user_message(user_input)
        memory.chat_memory.add_ai_message(response.content)

def document_qa_example():
    """
    Example of document Q&A using LangChain
    This example answers questions about a given text
    """
    
    # Sample document
    document = """
    LangChain is a framework for developing applications powered by language models. 
    It enables applications that are data-aware and agentic, allowing language models 
    to connect with other sources of data and interact with their environment. 
    The main value props of LangChain are:
    1. Components: modular abstractions for working with language models
    2. Chains: structured assemblies of components for specific use cases
    3. Agents: systems that use language models to make decisions about actions
    """
    
    # Initialize the LLM
    llm = ChatOpenAI(temperature=0.3, model="gpt-3.5-turbo")
    
    # Create a prompt template for Q&A
    prompt = ChatPromptTemplate.from_template("""
    Based on the following document, answer the question. If the answer is not in the document, say "I don't know based on the provided document."
    
    Document: {document}
    
    Question: {question}
    
    Answer:
    """)
    
    # Create the chain
    chain = prompt | llm
    
    print("📚 Document Q&A Example")
    print("Ask questions about LangChain based on the provided document")
    print("Type 'quit' to exit\n")
    
    while True:
        question = input("Question: ")
        if question.lower() == 'quit':
            break
        
        response = chain.invoke({
            "document": document,
            "question": question
        })
        
        print(f"Answer: {response.content}\n")

if __name__ == "__main__":
    print("Choose an example to run:")
    print("1. Conversational AI with Memory")
    print("2. Document Q&A")
    
    choice = input("\nEnter your choice (1 or 2): ")
    
    if choice == "1":
        chat_with_memory_example()
    elif choice == "2":
        document_qa_example()
    else:
        print("Invalid choice. Running Document Q&A example by default.")
        document_qa_example()