from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.controllers import tool_controller,form_controller

app = FastAPI()

origins = [
    "http://localhost:8080",   
    "http://localhost:5173",   # Vite default
    "http://127.0.0.1:5173",
    # Add production frontend URL later
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["*"] for development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tool_controller.router)
app.include_router(form_controller.router)