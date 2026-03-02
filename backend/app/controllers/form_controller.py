from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List
from app.core.database import get_db
from app.services.form_service import FormService
from app.schemas.form_schema import UserFormResponse,CreateFormRequest,SubmitFormRequest, FormStructuredResponse

router = APIRouter(prefix="/form", tags=["Form"])

@router.get("/user_forms/{email}", response_model=List[UserFormResponse])
def get_user_forms(email: str, db: Session = Depends(get_db)):
    return FormService.get_user_forms(db, email)

@router.post("/create-form")
def create_form(payload: CreateFormRequest, db: Session = Depends(get_db)):
    return FormService.create_form(
        db,
        tool_name=payload.tool_name,
        type_name=payload.type_name,
        user_id=payload.user_id
    )
@router.post("/submit")
def submit_form(payload: SubmitFormRequest, db: Session = Depends(get_db)):
    return FormService.submit_form(db, payload)

@router.get("/{form_id}", response_model=FormStructuredResponse)
def get_form(form_id: UUID, db: Session = Depends(get_db)):
    form = FormService.get_form_by_id(db, form_id)

    if not form:
        raise HTTPException(status_code=404, detail="Form not found")

    return form