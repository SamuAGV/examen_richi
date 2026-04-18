from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.category import Category
from schema.schema import CategoryCreate

router = APIRouter()

# CREATE categoría
@router.post("/categorias", status_code=201)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    # Verificar si ya existe una categoría con el mismo nombre
    existe = db.query(Category).filter(Category.nombre == category.nombre).first()
    if existe:
        raise HTTPException(status_code=400, detail="Ya existe una categoría con ese nombre")
    
    nueva = Category(**category.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

# READ todas las categorías
@router.get("/categorias")
def get_categories(db: Session = Depends(get_db)):
    return db.query(Category).all()

# READ categoría por ID
@router.get("/categorias/{id}")
def get_category(id: int, db: Session = Depends(get_db)):
    categoria = db.query(Category).filter(Category.id == id).first()
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return categoria

# UPDATE categoría
@router.put("/categorias/{id}")
def update_category(id: int, category: CategoryCreate, db: Session = Depends(get_db)):
    categoria = db.query(Category).filter(Category.id == id).first()
    
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    
    categoria.nombre = category.nombre
    db.commit()
    db.refresh(categoria)
    return {"mensaje": "Actualizado", "categoria": categoria}

# DELETE categoría
@router.delete("/categorias/{id}")
def delete_category(id: int, db: Session = Depends(get_db)):
    categoria = db.query(Category).filter(Category.id == id).first()
    
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    
    db.delete(categoria)
    db.commit()
    return {"mensaje": "Eliminado"}