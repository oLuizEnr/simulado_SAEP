import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware # Importante para conectar com o React

# Inicializa o banco de dados
def init_db():
    conn = sqlite3.connect('turmas.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS turmas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            professor TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

app = FastAPI()

# --- Configuração de CORS ---
# Isso é CRUCIAL para permitir que seu app React (rodando em outra porta)
# se comunique com esta API.
origins = [
    "http://localhost:5173", # Endereço padrão do React App
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelo de dados para a requisição (garante que os dados cheguem corretos)
class Turma(BaseModel):
    nome: str
    professor: str | None = None

@app.post("/turmas/", status_code=201)
def criar_turma(turma: Turma):
    conn = sqlite3.connect('turmas.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO turmas (nome, professor) VALUES (?, ?)', (turma.nome, turma.professor))
    conn.commit()
    conn.close()
    return {"mensagem": f"Turma '{turma.nome}' criada com sucesso."}

@app.get("/turmas/")
def listar_turmas():
    conn = sqlite3.connect('turmas.db')
    conn.row_factory = sqlite3.Row # Para facilitar o acesso por nome de coluna
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM turmas')
    turmas = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return turmas