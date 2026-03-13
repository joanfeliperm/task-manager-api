from fastapi import FastAPI

app = FastAPI()

tareas = [
    {"id":1, "titulo":"aprender FastAPI", "completada": False },
    {"id":2, "titulo": "hacer primer commit", "completada": True}
]

@app.get("/")
def inicio():
    return {"mensaje": "API de Tareas funcionando"}


@app.get("/tareas")
def obtener_tareas():
    return {"tareas": tareas}