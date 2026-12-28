from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session
from pathlib import Path

from app.api.dependencies import get_current_user
from app.db.session import get_db
from app.schemas.document import DocumentResponse
from app.services.document_service import DocumentService
from app.services.pdf_service import PDFservice
from app.services.chunking_service import ChunkingService
from app.core.config import settings
from app.services.embedding_service import EmbeddingService
from app.schemas.search import SearchResult,SearchRequest,SearchResponse
from app.services.search_service import SearchService
from app.schemas.chat import ChatRequest,ChatResponse

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)

@router.post(
    "/upload",
    response_model=DocumentResponse,
)
def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    return DocumentService.upload(
        db=db,
        file=file,
        owner_id=current_user.id,
    )

@router.get("/test")
def read_doc():
    pdf_path = (
        Path(settings.UPLOAD_DIR)
        / "94bdc91d-a9cd-4813-9e41-174a5ce2edc4.pdf"
    )

    text = PDFservice.extract_text(str(pdf_path))

    chunks = ChunkingService.chunk_text(text)

    return {
        "total_chunks": len(chunks),
        "first_chunk": chunks[0],
    }

@router.get("/", response_model=list[DocumentResponse])
def get_documents(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return DocumentService.get_documents(
        db=db,
        owner_id=current_user.id,
    )


@router.delete("/{document_id}")
def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    DocumentService.delete_document(
        db=db,
        document_id=document_id,
        owner_id=current_user.id,
    )

    return {
        "message": "Document deleted successfully."
    }

@router.post(
        "/search",
        response_model=SearchResponse)
def search_document(
    request:SearchRequest,
    current_user=Depends(get_current_user)
):
    results=SearchService.search(
        query=request.query,
        owner_id=current_user.id
    )
    matches=[]
    for result in results:
        payload=result.payload
        matches.append(
            SearchResult(
                score=result.score,
                document_id=payload["document_id"],
                filename=payload["filename"],
                chunk_index=payload["chunk_index"],
                text=payload["text"]
            )
        )

    return SearchResponse(matches=matches)



# @router.get("/test-embedding")
# def test_embed():
#     vector=EmbeddingService.embed("Revenue Increased by 20% this year") 
#     return{
#         "dimension":len(vector),
#         "first_10_values":vector[:10]
#     }
# @router.get("/test-similarity")
# def test_similarity():

#     v1 = EmbeddingService.embed(
#         "Company revenue increased."
#     )

#     v2 = EmbeddingService.embed(
#         "Business profits grew."
#     )

#     v3 = EmbeddingService.embed(
#         "I like eating pizza."
#     )

#     from numpy import dot
#     from numpy.linalg import norm

#     def cosine(a, b):
#         return dot(a, b) / (norm(a) * norm(b))

#     return {
#         "revenue_vs_profit": cosine(v1, v2),
#         "revenue_vs_pizza": cosine(v1, v3),
#     }
