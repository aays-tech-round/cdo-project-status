from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.tool_service import ToolService
from app.schemas.tool_schema import ToolCreate, ToolResponse
from typing import List

router = APIRouter(prefix="/tools", tags=["Tools"])

@router.post("/", response_model=ToolResponse)
def create_tool(payload: ToolCreate, db: Session = Depends(get_db)):
    return ToolService.create_tool(db, payload.tool_name)

@router.get("/", response_model=List[ToolResponse])
def get_tools(db: Session = Depends(get_db)):
    return ToolService.list_tools(db)