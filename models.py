# models.py
from pydantic import BaseModel, EmailStr, Field

class Student(BaseModel):
    fullname: str = Field(...)
    email: EmailStr = Field(...)
    course_of_study: str = Field(...)
    year: int = Field(..., gt=0)
    gpa: float = Field(..., ge=0.0, le=4.0)

    class Config:
        # Ejemplo de datos para la documentación de OpenAPI
        schema_extra = {
            "example": {
                "fullname": "Jane Doe",
                "email": "jdoe@x.edu.ng",
                "course_of_study": "Water resources engineering",
                "year": 4,
                "gpa": 3.5
            }
        }