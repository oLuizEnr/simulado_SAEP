import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

def iniciar_bd():
    conn = sqlite3.connect('principal.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS dimTurmas (
            id_turma INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_turma TEXT NOT NULL,
            id_professor INTEGER    
        )
    ''')
    conn.commit()
    conn.close()

iniciar_bd()

app = FastAPI()

origins = [
    'https://localhost:3000',
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_creations=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

class Turma(BaseModel):
    nome: str
    professor: str | None = None

@app.post("/turmas/", status_code=201)
def criar_turma(turma: Turma):
    conn = sqlite3.connect("principal.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO dimTurmas (nome_turma, id_professor) VALUES (?, ?)
    """)
    conn.commit()
    conn.close()
    return {"mensagem": f"Turma {turma.nome} criada com sucesso."}

@app.get("/turmas/")
def mostrar_turmas():
    conn = sqlite3.connect("principal.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM dimTurmas
    """)
    turmas = [dict(row) for row, in cursor.fetchall()]
    conn.commit()
    conn.close()
    return turmas