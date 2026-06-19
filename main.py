from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {
        "matricula": "2024118ISINF0008",
        "nome": "EDUARDA LARISSA NOGUEIRA DANTAS"
    }