from sqlalchemy.orm import Session,joinedload
from uuid import UUID
from app.models.models import Form, Tool,Section, Question,Response

class FormRepository:

    @staticmethod
    def get_forms_by_email(db: Session, email: str):
        return (
            db.query(
                Form.id.label("form_id"),
                Form.name.label("type_name"),
                Form.status,
                Tool.tool_name.label("tool"),
                Form.user_email.label("email")
            )
            .join(Tool, Form.tool_id == Tool.id)
            .filter(Form.user_email == email)
            .all()
        )
    
    @staticmethod
    def create_form(db: Session, tool_id, type_name, user_email):
        form = Form(
            name=type_name,
            tool_id=tool_id,
            user_email=user_email,
            status="draft"
        )
        db.add(form)
        db.commit()
        db.refresh(form)
        return form

    @staticmethod
    def get_tool_by_name(db: Session, tool_name: str):
        return db.query(Tool).filter(Tool.tool_name == tool_name).first()

    @staticmethod
    def get_full_structure(db: Session, tool_id):
        sections = (
            db.query(Section)
            .filter(Section.tool_id == tool_id)
            .order_by(Section.order)
            .all()
        )
        return sections
    
    @staticmethod
    def upsert_response(db: Session, form_id, question_id, answer, comment, user):
        existing = (
            db.query(Response)
            .filter(
                Response.form_id == form_id,
                Response.question_id == question_id
            )
            .first()
        )

        if existing:
            existing.answer_bit = answer
            existing.comment = comment
        else:
            new_response = Response(
                form_id=form_id,
                question_id=question_id,
                answer_bit=answer,
                comment=comment,
                user=user
            )
            db.add(new_response)

    @staticmethod
    def mark_form_status(db: Session, form_id, status):
        form = db.query(Form).filter(Form.id == form_id).first()
        if form:
            form.status = status

    @staticmethod
    def fetch_form_structure(db: Session, form_id: UUID):

        form = (
            db.query(Form)
            .options(
                joinedload(Form.tool)
                .joinedload(Tool.sections)
                .joinedload(Section.questions),
                joinedload(Form.responses)
            )
            .filter(Form.id == form_id)
            .first()
        )

        if not form:
            return None
        response_map = {
            response.question_id: response
            for response in form.responses
        }

        return {
            "message": "Form fetched successfully",
            "form_id": str(form.id),
            "structure": {
                "tool": form.name,
                "tool_type": form.tool.tool_name,
                "form_id": str(form.id),
                "sections": [
                    {
                        "section": section.name,
                        "order": section.order,
                        "questions": [
                            {
                                "id": str(question.id),
                                "question": question.question_text,
                                "description": question.description,
                                "subDimension": question.sub_dimension,
                                "response": (
                                    response_map.get(question.id).answer_bit
                                    if response_map.get(question.id)
                                    else None
                                ),
                                "comment": (
                                    response_map.get(question.id).comment
                                    if response_map.get(question.id)
                                    else ""
                                ),
                            }
                            for question in section.questions
                        ],
                    }
                    for section in form.tool.sections
                ],
            },
        }