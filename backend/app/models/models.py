import uuid
from sqlalchemy.dialects.mssql import UNIQUEIDENTIFIER
from app.core.database import Base
from sqlalchemy import Column, String, Integer, Text, Boolean, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship


class Tool(Base):
    __tablename__ = "tool"
    __table_args__ = {"schema": "df"}

    id = Column(UNIQUEIDENTIFIER, primary_key=True)
    tool_name = Column(String(200), nullable=False)

    forms = relationship("Form", back_populates="tool")
    sections = relationship("Section", back_populates="tool")

class Form(Base):
    __tablename__ = "form"
    __table_args__ = {"schema": "df"}

    id = Column(UNIQUEIDENTIFIER, primary_key=True, default=uuid.uuid4)
    name = Column(String(200), nullable=False, unique=True)
    tool_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("df.tool.id"),
        nullable=False
    )
    user_email = Column(String(255), nullable=False)
    status = Column(String(50), nullable=False)

    tool = relationship("Tool", back_populates="forms")
    responses = relationship("Response", back_populates="form")


class Section(Base):
    __tablename__ = "sections"
    __table_args__ = {"schema": "df"}

    id = Column(UNIQUEIDENTIFIER, primary_key=True, default=uuid.uuid4)
    tool_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("df.tool.id"),
        nullable=False
    )
    name = Column(String(200), nullable=False)
    order = Column(Integer, nullable=False)

    tool = relationship("Tool", back_populates="sections")
    questions = relationship("Question", back_populates="section")


class Question(Base):
    __tablename__ = "questions"
    __table_args__ = {"schema": "df"}

    id = Column(UNIQUEIDENTIFIER, primary_key=True, default=uuid.uuid4)
    section_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("df.sections.id"),
        nullable=False
    )

    question_text = Column(Text, nullable=False)
    description = Column(Text, nullable=False)
    sub_dimension = Column(String(200))
    order = Column(Integer, nullable=False)

    section = relationship("Section", back_populates="questions")
    responses = relationship("Response", back_populates="question")


class Response(Base):
    __tablename__ = "response"
    __table_args__ = {"schema": "df"}

    id = Column(UNIQUEIDENTIFIER, primary_key=True, default=uuid.uuid4)
    form_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("df.form.id")
    )
    question_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("df.questions.id")
    )

    answer_bit = Column(Text, nullable=True)
    comment = Column(Text)
    user = Column(String(255), nullable=False)

    form = relationship("Form", back_populates="responses")
    question = relationship("Question", back_populates="responses")