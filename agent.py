from langchain_community.llms import Ollama 
llm = Ollama(model="llama3")
while True:
    print("waiting for input")
    question = input("What you wish to know?")
    if question.lower() == "exit":
        break
    print("thinking...")
    response = llm.invoke(question)
    print("AI:", response)
