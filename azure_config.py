from langchain_ollama import ChatOllama

def obtener_modelo_azure(temperatura=0.0):
    return ChatOllama(model="llama3.2", temperature=temperatura)