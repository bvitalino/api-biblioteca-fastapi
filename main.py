from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Estrutura do livro
class Livro(BaseModel):
    titulo: str
    autor: str
    ano: int
    disponivel: bool

# Lista de armazenamento
livros = []

# Página inicial
@app.get("/")
def home():
    return {"msg": "API da biblioteca rodando"}

# 1 - adicionar livro
@app.post("/livro")
def adicionar_livro(livro: Livro):
    livros.append(livro)
    return {"msg": f"Livro '{livro.titulo}' cadastrado com sucesso"}

# 2 - listar todos
@app.get("/livros")
def ver_livros():
    return livros

# 3 - buscar por título
@app.get("/livro/{titulo}")
def procurar_livro(titulo: str):
    for item in livros:
        if item.titulo.lower() == titulo.lower():
            return item
    return {"msg": "Livro não encontrado"}

# 4 - filtrar por disponibilidade
@app.get("/livros/filtrar")
def filtrar(disponivel: bool):
    filtrados = [item for item in livros if item.disponivel == disponivel]
    return filtrados

# 5 - extra: total de livros
@app.get("/livros/quantidade")
def total_livros():
    quantidade = len(livros)
    return {"total": quantidade}
