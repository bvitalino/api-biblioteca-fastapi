from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{"message": "FastApi funcionando no meu Linux!"}