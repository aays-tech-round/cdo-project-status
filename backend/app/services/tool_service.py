from sqlalchemy.orm import Session
from app.repositories.tool_repository import ToolRepository

class ToolService:

    @staticmethod
    def create_tool(db: Session, tool_name: str):
        return ToolRepository.create(db, tool_name)

    @staticmethod
    def list_tools(db: Session):
        return ToolRepository.get_all(db)