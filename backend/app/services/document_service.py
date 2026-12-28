from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.repositories.document_repository import DocumentRepository
from app.services.storage_service import StorageService
from app.services.pdf_service import PDFservice
from app.services.chunking_service import ChunkingService
from app.services.embedding_service import EmbeddingService
from app.services.vector_service import VectorService


class DocumentService:

    @staticmethod
    def upload(
        db: Session,
        file: UploadFile,
        owner_id: int,
    ):
        
        
        
        
        filename, path = StorageService.save(file)

        document= DocumentRepository.create(
            db=db,
            filename=filename,
            storage_path=path,
            file_type=file.content_type,
            owner_id=owner_id,
        )
        text=PDFservice.extract_text(document.storage_path)
        print(f"Extracted {len(text)} characters")
        chunks=ChunkingService.chunk_text(text)
        print(f"Generated {len(chunks)} chunks")
        for chunk in chunks:
            print("Generating embeddings...")
            embedding=EmbeddingService.embed(chunk.text)
            VectorService.store_chunk(
                document_id=document.id,
                owner_id=owner_id,
                filename=document.filename,
                chunk_index=chunk.chunk_index,
                text=chunk.text,
                embedding=embedding,
            )
            print("Uploading vectors to Qdrant...")

        return document
    @staticmethod
    def get_documents(
        db: Session,
        owner_id: int,
    ):
        return DocumentRepository.get_by_owner(
            db=db,
            owner_id=owner_id,
        )


    @staticmethod
    def delete_document(
        db: Session,
        document_id: int,
        owner_id: int,
    ):
        document = DocumentRepository.get_by_id(
            db=db,
            document_id=document_id,
            owner_id=owner_id,
        )

        if document is None:
            return

        DocumentRepository.delete(
            db=db,
            document=document,
        )