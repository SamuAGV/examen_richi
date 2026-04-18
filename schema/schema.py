from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CategoryCreate(BaseModel):
    nombre: str

class CategoryResponse(CategoryCreate):
    id: int
    
    class Config:
        from_attributes = True

class CourseCreate(BaseModel):
    nombre: str
    descripcion: str
    categoria_id: int
    precio: float

class CourseResponse(CourseCreate):
    id: int
    fecha_creacion: datetime
    
    class Config:
        from_attributes = True