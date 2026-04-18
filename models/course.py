from sqlalchemy import Column, Integer, String, Text, ForeignKey, DECIMAL, DateTime
from datetime import datetime
from database import Base

class Course(Base):
    __tablename__ = "cursos"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(Text)
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    precio = Column(DECIMAL(10,2))
    fecha_creacion = Column(DateTime, default=datetime.utcnow)