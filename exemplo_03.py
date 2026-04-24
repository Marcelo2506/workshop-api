from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/outra_funcionalidade")
def pegar_recurso():
    return "message"
