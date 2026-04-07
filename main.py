from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Modelo do livro
class Livro(BaseModel):
    titulo: str
    autor: str
    ano: int
    disponivel: bool


# Lista em memória 
acervo: List[Livro] = []


# 1 cadastrar livro
@app.post("/livro")
def cadastrar_livro(livro: Livro):
    acervo.append(livro)
    return {"message": f"O livro {livro.titulo} foi adicionado ao acervo"}


# 2 listar livros
@app.get("/livros")
def listar_livros():
    return acervo


# 3 buscar livro por título
@app.get("/livro/{titulo}")
def buscar_livro(titulo: str):
    for livro in acervo:
        if livro.titulo.lower() == titulo.lower():
            return livro

    return {"message": "Livro não encontrado"}


# 4 filtrar disponibilidade
@app.get("/livros/filtrar")
def filtrar_disponibilidade(disponivel: bool):

    resultado = []

    for livro in acervo:
        if livro.disponivel == disponivel:
            resultado.append(livro)

    return resultado


# 5 endpoint extra
@app.get("/livros/quantidade")
def quantidade_livros():
    return {"total_de_livros": len(acervo)}
