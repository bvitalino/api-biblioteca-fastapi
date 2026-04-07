from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Livro(BaseModel):
    titulo: str
    autor: str
    ano: int
    disponivel: bool

acervo: List[Livro] = []

@app.post("/livro")
def cadastrar(livro: Livro):
    acervo.append(livro)
    return {"message": f"O livro {livro.titulo} foi adicionado"}

@app.get("/livros")
def listar():
    return acervo

@app.get("/livro/{titulo}")
def buscar(titulo: str):
    for livro in acervo:
        if livro.titulo.lower() == titulo.lower():
            return livro
    return {"message": "Livro não encontrado"}

@app.get("/livros/filtrar")
def filtrar(disponivel: bool):
    return [livro for livro in acervo if livro.disponivel == disponivel]

@app.get("/livros/quantidade")
def quantidade():
    return {"total": len(acervo)}