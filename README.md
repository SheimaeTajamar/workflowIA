# 🧠 Enjambre de Consultoría IA

Asistente multiagente en el que un **router basado en LLM** analiza cada consulta y la deriva al agente especialista adecuado, cada uno con sus propias herramientas.

**Python · LangChain · Streamlit · Ollama · Azure OpenAI (versión original)**

![Interfaz del Enjambre de Consultoría IA respondiendo qué es un Transformer](docs/demo.png)
## 🎯 Qué problema resuelve

No todas las preguntas se resuelven igual. Un LLM puede fallar en cálculos o inventar datos. Este proyecto separa responsabilidades para apoyar cada respuesta en una herramienta adecuada:

| Agente | Cuándo actúa | Herramienta |
|---|---|---|
| 🔎 Investigador Senior | Conceptos, definiciones e historia | Wikipedia en español |
| 🧮 Analista de Datos | Operaciones y cálculos | `numexpr` |
| 👋 Recepción | Saludos sencillos | Regla en Python, sin llamar al modelo |

## 🏗️ Arquitectura

```mermaid
flowchart LR
    U[Usuario] --> UI[Streamlit]
    UI --> R{Router}
    R -->|saludo| S[Respuesta fija]
    R -->|calculo| A[Analista de Datos]
    R -->|investigacion| I[Investigador Senior]
    A --> N[(numexpr)]
    I --> W[(Wikipedia)]
```

## 💡 Decisiones de diseño

- **Router con temperatura 0** para clasificar de la forma más estable posible.
- **Saludos resueltos sin LLM**, para evitar llamadas y búsquedas innecesarias.
- **Cálculo delegado a una librería**, en lugar de confiar en la aritmética del modelo.
- **Proveedor del modelo aislado** en `azure_config.py`: pasar de Azure OpenAI a Ollama no requirió cambiar los agentes.

## 🚀 Ejecución en local

Requisitos: Python 3.12, [Ollama](https://ollama.com) y conexión a internet para Wikipedia.

```powershell
git clone https://github.com/SheimaeTajamar/workflowIA.git
cd workflowIA
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull llama3.2
streamlit run app.py
```

La aplicación se abre en `http://localhost:8501`.

## 💬 Ejemplos

- `¿Qué es un Transformer?` → Investigador Senior
- `¿Cuánto es la raíz cuadrada de 144 por 5?` → Analista de Datos
- `Hola` → saludo, sin consultar al modelo

## 📁 Estructura

```
app.py             Interfaz y orquestación
enrutador.py       Clasificación de la intención
agentes.py         Agentes especializados
herramientas.py    Wikipedia y calculadora
azure_config.py    Configuración del modelo (el nombre viene de la versión en Azure)
```

## ⚠️ Limitaciones

- El modelo local es pequeño y puede equivocarse o elegir mal la herramienta.
- Cada consulta es independiente: no hay memoria de conversación.
- La información depende de lo que devuelva Wikipedia.

## 🔭 Próximos pasos

- [ ] Memoria de conversación
- [ ] Mostrar las fuentes consultadas
- [ ] Pruebas automáticas del router
- [ ] Agente RAG sobre documentos propios

## 👩‍💻 Autora

**Chaima El Moussaoui** · [LinkedIn](https://www.linkedin.com/in/chaima-el-moussaoui/)