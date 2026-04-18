from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from models.course import Course
from schema.schema import CourseCreate
from datetime import datetime

router = APIRouter()

# CREATE
@router.post("/cursos", status_code=201)
def create_course(course: CourseCreate, db: Session = Depends(get_db)):
    nuevo = Course(**course.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

# READ + FILTROS
@router.get("/cursos")
def get_courses(
    categoria: int = Query(None, description="ID de la categoría"),
    fecha_inicio: str = Query(None, description="Fecha inicio (ISO format)"),
    fecha_fin: str = Query(None, description="Fecha fin (ISO format)"),
    db: Session = Depends(get_db)
):
    query = db.query(Course)

    if categoria:
        query = query.filter(Course.categoria_id == categoria)

    if fecha_inicio and fecha_fin:
        query = query.filter(
            Course.fecha_creacion.between(
                datetime.fromisoformat(fecha_inicio),
                datetime.fromisoformat(fecha_fin)
            )
        )

    cursos = query.all()
    return cursos

# READ BY ID
@router.get("/cursos/{id}")
def get_course(id: int, db: Session = Depends(get_db)):
    curso = db.query(Course).filter(Course.id == id).first()
    if not curso:
        raise HTTPException(status_code=404, detail="Curso no encontrado")
    return curso

# UPDATE
@router.put("/cursos/{id}")
def update_course(id: int, course: CourseCreate, db: Session = Depends(get_db)):
    curso = db.query(Course).filter(Course.id == id).first()
    
    if not curso:
        raise HTTPException(status_code=404, detail="Curso no encontrado")

    for key, value in course.dict().items():
        setattr(curso, key, value)

    db.commit()
    db.refresh(curso)
    return {"mensaje": "Actualizado", "curso": curso}

# DELETE
@router.delete("/cursos/{id}")
def delete_course(id: int, db: Session = Depends(get_db)):
    curso = db.query(Course).filter(Course.id == id).first()
    
    if not curso:
        raise HTTPException(status_code=404, detail="Curso no encontrado")
    
    db.delete(curso)
    db.commit()
    return {"mensaje": "Eliminado"}