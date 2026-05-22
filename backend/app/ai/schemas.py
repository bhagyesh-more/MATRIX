from pydantic import BaseModel
from typing import Dict, List

class AiQuery(BaseModel):
    query: str
    filters: Dict[str, str] | None = None

class AiResponse(BaseModel):
    query: str
    results: List[Dict[str, str]]
    metadata: Dict[str, str] | None = None
