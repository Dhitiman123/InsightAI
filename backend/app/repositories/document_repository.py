from sqlalchemy.orm import Session
from app.models.document import Document

class DocumentRepository:
    @staticmethod
    def create(
        db:Session,
        filename:str,
        storage_path:str,
        file_type:str,
        owner_id:int
    ):
        document=Document(
            filename=filename,
            storage_path=storage_path,
            file_type=file_type,
            owner_id=owner_id
        )

        db.add(document)
        db.commit()
        db.refresh(document)

        return document
    @staticmethod
    def get_by_owner(
        db: Session,
        owner_id: int,
    ):
        return (
            db.query(Document)
            .filter(Document.owner_id == owner_id)
            .all()
        )

    @staticmethod
    def get_by_id(
        db: Session,
        document_id: int,
        owner_id: int,
    ):
        return (
            db.query(Document)
            .filter(
                Document.id == document_id,
                Document.owner_id == owner_id,
            )
            .first()
        )

    @staticmethod
    def delete(
        db: Session,
        document: Document,
    ):
        db.delete(document)
        db.commit()
