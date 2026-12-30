from pydantic import BaseModel, Field, ValidationError


class SearchRequest(BaseModel):
    query: str
    k: int = Field(default=2, ge=1, le=10)


SearchRequest(query="refund")
SearchRequest(query="refund", k="abc")
SearchRequest(query="refund", k=50)
SearchRequest(query="refund", k="5")