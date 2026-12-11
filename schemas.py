from pydantic import BaseModel, Field, ConfigDict


class ChatInput(BaseModel):
    session_id: str = Field(min_length=1, max_length=100)
    message: str = Field(min_length=2, max_length=2000)

    model_config = ConfigDict(extra="forbid")


class PredictionInput(BaseModel):
    hours_studied: float = Field(ge=0, le=24)
    attendance_percentage: float = Field(ge=0, le=100)
    assignments_completed: int = Field(ge=0, le=100)

    model_config = ConfigDict(extra="forbid")