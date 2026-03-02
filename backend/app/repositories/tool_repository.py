from sqlalchemy.orm import Session
from app.models.models import Tool

class ToolRepository:

    @staticmethod
    def create(db: Session, tool_name: str):
        tool = Tool(tool_name=tool_name)
        db.add(tool)
        db.commit()
        db.refresh(tool)
        return tool

    @staticmethod
    def get_all(db: Session):
        return db.query(Tool).all()