# routes/student.py
from fastapi import APIRouter, Body
from fastapi.encoders import jsonable_encoder
from database import student_collection
from models import Student

router = APIRouter()

# Operación POST: Crear un nuevo estudiante
@router.post("/", response_description="Student data added into the database")
async def add_student_data(student: Student = Body(...)):
    student = jsonable_encoder(student)
    new_student = await student_collection.insert_one(student)
    # Aquí se devolvería el estudiante creado con su ID
    return {"message": "Student created successfully"}

# Operación GET: Listar todos los estudiantes
@router.get("/", response_description="Students retrieved")
async def get_students():
    students = []
    async for student in student_collection.find():
        # convertir ObjectId a string para que sea JSON-serializable
        if "_id" in student:
            student["_id"] = str(student["_id"])
        students.append(student)
    return students

# Otras rutas para GET por ID, PUT, DELETE...