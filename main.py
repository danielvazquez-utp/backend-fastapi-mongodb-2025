import uvicorn
from typing import Union
from fastapi import FastAPI
from routes.student import router as StudentRouter

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}

# Incluir las rutas, por ejemplo, bajo el prefijo "/students"
app.include_router(StudentRouter, tags=["Students"], prefix="/students")

if __name__ == "__main__":
    # Ejecutar en el puerto 9000
    uvicorn.run("main:app", host="0.0.0.0", port=9000, reload=True)