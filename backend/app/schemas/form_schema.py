from pydantic import BaseModel
from uuid import UUID
from typing import List, Optional

class UserFormResponse(BaseModel):
    form_id: UUID
    type_name: str
    status: str
    tool: str
    email: str

    class Config:
        from_attributes = True

class CreateFormRequest(BaseModel):
    tool_name: str
    type_name: str
    user_id: str


class QuestionStructure(BaseModel):
    id: UUID
    question: str
    description: str
    subDimension: Optional[str]
    response: Optional[str] = None
    comment: str = ""


class SectionStructure(BaseModel):
    section: str
    order: int
    questions: List[QuestionStructure]


class FormStructureResponse(BaseModel):
    form_id: UUID
    structure: dict

class SubmitQuestion(BaseModel):
    id: UUID
    response: Optional[str]
    comment: Optional[str] = ""


class SubmitSection(BaseModel):
    section: str
    questions: List[SubmitQuestion]


class SubmitStructure(BaseModel):
    tool: str
    tool_type: str
    form_id: UUID
    sections: List[SubmitSection]


class SubmitFormRequest(BaseModel):
    user_id : str
    status : str
    structure: SubmitStructure

class QuestionResponse(BaseModel):
    id: UUID
    question: str
    description: Optional[str]
    subDimension: Optional[str]
    response: Optional[str]
    comment: Optional[str]


class SectionResponse(BaseModel):
    section: str
    order: int
    questions: List[QuestionResponse]


class StructureResponse(BaseModel):
    tool: str
    tool_type: str
    form_id: UUID
    sections: List[SectionResponse]


class FormStructuredResponse(BaseModel):
    message: str
    form_id: UUID
    structure: StructureResponse