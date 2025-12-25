import uvicorn
from fastapi import FastAPI, Request
from src.graphs.graph_builder import GraphBuilder
from src.llms.groqllm import GroqLLM

app = FastAPI()

SUPPORTED_LANGS = {"english", "hindi", "french", "spanish", "telugu"}
TRANSLATION_LANGS = {"hindi", "french", "spanish", "telugu"}


@app.post("/blogs")
async def create_blogs(request: Request):
    data = await request.json()

    topic = (data.get("topic") or "").strip()
    language = (data.get("current_language") or "english").strip().lower()

    if not topic:
        return {"error": "topic is required"}

    # Normalize common shortcuts
    if language == "hi":
        language = "hindi"
    elif language == "fr":
        language = "french"
    elif language == "es":
        language = "spanish"
    elif language in {"te", "tel"}:
        language = "telugu"

    # Validate
    if language not in SUPPORTED_LANGS:
        language = "english"

    llm = GroqLLM().get_llm()
    graph_builder = GraphBuilder(llm)

    usecase = "language" if language in TRANSLATION_LANGS else "topic"
    graph = graph_builder.setup_graph(usecase=usecase)

    state = graph.invoke({"topic": topic, "current_language": language})
    return {"data": state}


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
