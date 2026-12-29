# enrutador.py
import unicodedata

from azure_config import obtener_modelo_azure
from langchain_core.prompts import ChatPromptTemplate

SALUDOS = {"hola", "buenas", "buenos dias", "buenas tardes", "buenas noches", "hey", "hello"}

PROMPT_ROUTER = ChatPromptTemplate.from_messages([
    ("system",
     "You are a strict intent classifier. Never answer the user's query. "
     "Output exactly one word, with no punctuation or explanation:\n"
     "- calculo: math operations, calculations or numerical logic.\n"
     "- investigacion: facts, definitions, history, theory or general knowledge."),
    ("human", "{consulta}"),
])


def normalizar(texto: str) -> str:
    """Pasa a minúsculas y quita acentos y signos de los extremos."""
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return texto.strip(" \n\t!¡?¿.,")


def clasificar_intencion(consulta: str) -> str:
    """Devuelve 'saludo', 'calculo' o 'investigacion'."""
    # Los saludos se detectan sin llamar al modelo
    if normalizar(consulta) in SALUDOS:
        return "saludo"

    cadena = PROMPT_ROUTER | obtener_modelo_azure(temperatura=0.0)
    respuesta = normalizar(cadena.invoke({"consulta": consulta}).content)

    return "calculo" if "calculo" in respuesta else "investigacion"