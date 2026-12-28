from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.search_service import SearchService
from app.api.dependencies import get_current_user

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post(
    "",
    response_model=ChatResponse
)
def chat(
    request: ChatRequest,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    answer=SearchService.chat(
        db=db,
        owner_id=current_user.id,
        question=request.question
    )
    return ChatResponse(answer=answer)
    # answer = SearchService.chat(
    #     db=db,
    #     question=request.question,
    # )

    # return ChatResponse(answer=answer)