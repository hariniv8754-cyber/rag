from fastapi import APIRouter, Query

from db import get_messages


router = APIRouter()


@router.get("/history")
def history(
    session_id: str = Query(min_length=1, max_length=100)
):

    messages = get_messages(session_id)

    return {
        "session_id": session_id,
        "history": messages
    }