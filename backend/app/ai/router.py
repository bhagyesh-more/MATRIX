from fastapi import APIRouter, Depends

from app.ai.schemas import AiQuery, AiResponse
from app.ai.service import AiService
from app.auth.deps import get_current_user

router = APIRouter(tags=['ai'])

@router.post('/search', response_model=AiResponse)
async def semantic_search(payload: AiQuery, user=Depends(get_current_user)):
    return await AiService.semantic_search(payload.query, payload.filters)
