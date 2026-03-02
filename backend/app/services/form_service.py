from sqlalchemy.orm import Session
from app.repositories.form_repository import FormRepository
from uuid import UUID

class FormService:

    @staticmethod
    def get_user_forms(db: Session, email: str):
        form_list = FormRepository.get_forms_by_email(db, email)
        if not form_list:
            return []
        return form_list
    
    @staticmethod
    def create_form(db: Session, tool_name: str, type_name: str, user_id: str):

        # 1️⃣ Get Tool
        tool = FormRepository.get_tool_by_name(db, tool_name)
        if not tool:
            raise Exception("Tool not found")

        # 2️⃣ Create Form
        form = FormRepository.create_form(
            db,
            tool_id=tool.id,
            type_name=type_name,
            user_email=user_id
        )

        # 3️⃣ Fetch full structure
        sections = FormRepository.get_full_structure(db, tool.id)

        structure_sections = []

        for section in sections:
            questions_data = []

            for question in section.questions:
                questions_data.append({
                    "id": question.id,
                    "question": question.question_text,
                    "description": question.description,
                    "subDimension": question.sub_dimension,
                    "response": None,
                    "comment": ""
                })

            structure_sections.append({
                "section": section.name,
                "order": section.order,
                "questions": questions_data
            })

        return {
            "form_id": form.id,
            "structure": {
                "tool": tool.tool_name,
                "tool_type": type_name,
                "sections": structure_sections
            }
        }
    
    @staticmethod
    def submit_form(db: Session, payload):

        structure = payload.structure
        form_id = structure.form_id
        status = payload.status
        user = payload.user_id

        # Loop through sections & questions
        for section in structure.sections:
            for question in section.questions:

                FormRepository.upsert_response(
                    db=db,
                    form_id=form_id,
                    question_id=question.id,
                    answer=question.response,
                    comment=question.comment,
                    user=user  # or derive from auth
                )

        # Update form status
        FormRepository.mark_form_status(db, form_id,status)

        db.commit()

        return {
            "message": "Form submitted successfully",
            "form_id": form_id,
            "structure": structure
        }
    @staticmethod   
    def get_form_by_id(db: Session, form_id: UUID):
        return FormRepository.fetch_form_structure(db, form_id)