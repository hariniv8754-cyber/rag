from contextlib import asynccontextmanager
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from db import init_db
from services.retriever import DocumentRetriever
from services.llm import LLMService
from services.ml import load_model

from routers import chat, predict, history


load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):

    init_db()

    app.state.retriever = DocumentRetriever()
    app.state.retriever.load_documents()

    app.state.llm = LLMService()

    app.state.ml_model = load_model()

    yield


app = FastAPI(
    title="Student AI Mentor",
    description="RAG chatbot and ML student marks prediction API",
    version="1.0.0",
    lifespan=lifespan
)


app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


app.include_router(chat.router)
app.include_router(predict.router)
app.include_router(history.router)


@app.get("/")
def home():

    return FileResponse(
        Path("static/index.html")
    )


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "application": "Student AI Mentor"
    }