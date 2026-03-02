import pandas as pd
import uuid
import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from urllib.parse import quote_plus
from dotenv import load_dotenv
load_dotenv()
# ==========================
# 🔹 CONFIG
# ==========================

EXCEL_PATH = "Project_Readiness_Questionnaire_Framework.xlsx"

DB_USERNAME = os.getenv("DB_USERNAME")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_SERVER = os.getenv("DB_SERVER")
DB_NAME = os.getenv("DB_NAME")

params = quote_plus(
    f"DRIVER={{ODBC Driver 18 for SQL Server}};"
    f"SERVER={DB_SERVER};"
    f"DATABASE={DB_NAME};"
    f"UID={DB_USERNAME};"
    f"PWD={DB_PASSWORD};"
    f"Encrypt=yes;"
    f"TrustServerCertificate=no;"
)

engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")
Session = sessionmaker(bind=engine)


def safe_str(value):
    if pd.isna(value):
        return ""
    return str(value).strip()

def seed_from_excel():
    session = Session()

    try:
        xls = pd.ExcelFile(EXCEL_PATH)

        for sheet_name in xls.sheet_names:
            print(f"\nProcessing Tool: {sheet_name}")
            df = pd.read_excel(xls, sheet_name=sheet_name)
            
            # Clean up column names (remove hidden spaces and standardize)
            df.columns = [str(c).strip() for c in df.columns]
            
            # Map the actual Excel headers to our database logic
            # Excel Name -> Logic Variable
            col_map = {
                "Category": "Category",
                "Sub Dimension": "Sub Dimension",
                "Questionnaire": "Questionnaire",
                "Description": "Description"
            }

            # Check if required columns exist in this sheet
            if "Category" not in df.columns or "Questionnaire" not in df.columns:
                print(f"⚠️ Skipping sheet '{sheet_name}': Required columns not found.")
                print(f"   Available columns: {df.columns.tolist()}")
                continue

            tool_id = str(uuid.uuid4())

            # 1. Insert Tool
            session.execute(text("""
                INSERT INTO df.tool (id, tool_name)
                VALUES (:tool_id, :tool_name)
            """), {"tool_id": tool_id, "tool_name": sheet_name.strip()})

            # Get unique categories (Sections)
            categories = (
                df["Category"]
                .dropna()
                .astype(str)
                .str.strip()
                .unique()
                .tolist()
            )

            for cat_index, cat_name in enumerate(categories, start=1):
                section_id = str(uuid.uuid4())

                # 2. Insert Section (Category)
                session.execute(text("""
                    INSERT INTO df.sections (id, tool_id, name, [order])
                    VALUES (:section_id, :tool_id, :section_name, :order)
                """), {
                    "section_id": section_id,
                    "tool_id": tool_id,
                    "section_name": cat_name,
                    "order": cat_index
                })

                # Filter rows for this specific category
                category_df = df[df["Category"].astype(str).str.strip() == cat_name]
                questions_to_insert = []

                for q_index, (_, row) in enumerate(category_df.iterrows(), start=1):
                    questions_to_insert.append({
                        "id": str(uuid.uuid4()),
                        "section_id": section_id,
                        "question_text": safe_str(row.get("Questionnaire")),
                        "description": safe_str(row.get("Description")),
                        "sub_dimension": safe_str(row.get("Sub Dimension")),
                        "order": q_index
                    })

                # 3. Insert Questions
                if questions_to_insert:
                    session.execute(text("""
                        INSERT INTO df.questions (id, section_id, question_text, [description], sub_dimension, [order])
                        VALUES (:id, :section_id, :question_text, :description, :sub_dimension, :order)
                    """), questions_to_insert)

        session.commit()
        print("\n✅ Data seeded successfully!")

    except Exception as e:
        session.rollback()
        print(f"❌ Error: {e}")
        raise
    finally:
        session.close()

if __name__ == "__main__": seed_from_excel()