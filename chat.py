from fastapi import APIRouter, HTTPException, Request

from schemas import ChatInput
from db import save_message


router = APIRouter()


@router.post("/chat")
def chat(data: ChatInput, request: Request):

    rag = request.app.state.retriever
    llm = request.app.state.llm

    save_message(
        data.session_id,
        "user",
        data.message
    )

    results = rag.retrieve(data.message)

    if not results or results[0]["score"] < 0.08:

        answer = "Not found in the provided documents."

        sources = []

    else:

        try:
            answer = llm.generate_answer(
                data.message,
                results
            )

            sources = list(dict.fromkeys(
                item["source"] for item in results
            ))

        except Exception as error:

            raise HTTPException(
                status_code=502,
                detail="LLM service error. Check your API key and connection."
            )

    save_message(
        data.session_id,
        "assistant",
        answer
    )

    return {
        "session_id": data.session_id,
        "answer": answer,
        "sources": sources
    }