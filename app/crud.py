import uuid
from sqlalchemy.orm import Session
from . import models

def create_file(db: Session, filename: str) -> models.File:
    db_file = models.File(id=str(uuid.uuid4()), filename=filename)
    db.add(db_file)
    db.commit()
    db.refresh(db_file)
    return db_file

def get_file(db: Session, file_id: str):
    return db.query(models.File).filter(models.File.id == file_id).first()

def get_files(db: Session):
    return db.query(models.File).all()

def update_file_status(db: Session, file_id: str, status: str, progress: int = None, content: str = None):
    db_file = get_file(db, file_id)
    if db_file:
        db_file.status = status
        if progress is not None:
            db_file.progress = progress
        if content:
            db_file.content = content
        db.commit()
        db.refresh(db_file)
    return db_file

def delete_file(db: Session, file_id: str):
    db_file = get_file(db, file_id)
    if db_file:
        db.delete(db_file)
        db.commit()
    return db_file
