from pydantic import BaseModel
from uuid import UUID

class ToolCreate(BaseModel):
    tool_name: str

class ToolResponse(BaseModel):
    id: UUID
    tool_name: str

    class Config:
        from_attributes = True