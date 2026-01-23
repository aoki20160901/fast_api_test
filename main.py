from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

# ===== CORS 設定（Flutter Web 対応）=====
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 開発中は * でOK
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class User(BaseModel):
    id: int
    name: str

@app.get("/users", response_model=List[User])
def get_users():
    return [
        {"id": 1, "name": "Alice"},
        {"id": 2, "name": "Bob"},
    ]
