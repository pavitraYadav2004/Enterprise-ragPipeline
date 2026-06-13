from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from app.rag_pipeline import EnterpriseRAGPipeline
from app.auth import get_current_user, User
from app.rbac import RBACManager

app = FastAPI(
    title="Enterprise RAG Intelligence System",
    description="Secure, context-aware RAG system with RBAC enforcement",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

rag_pipeline = EnterpriseRAGPipeline()
rbac_manager = RBACManager()


class QueryRequest(BaseModel):
    query: str
    user_id: str
    role: str


class QueryResponse(BaseModel):
    answer: str
    sources: list
    confidence: float
    citations: list
    access_denied_sources: list


@app.on_event("startup")
async def startup_event():
    """Initialize and index all enterprise data on startup."""
    print("Initializing Enterprise RAG Pipeline...")
    rag_pipeline.initialize()
    print("RAG Pipeline ready.")


@app.post("/query", response_model=QueryResponse)
async def query_enterprise_data(request: QueryRequest):
    """
    Main query endpoint. Enforces RBAC before retrieval.
    """
    # Get allowed data sources for this role
    allowed_sources = rbac_manager.get_allowed_sources(request.role)

    if not allowed_sources:
        raise HTTPException(
            status_code=403,
            detail=f"Role '{request.role}' has no data access permissions."
        )

    # Run RAG pipeline with access control
    result = rag_pipeline.query(
        query=request.query,
        user_id=request.user_id,
        role=request.role,
        allowed_sources=allowed_sources
    )

    return QueryResponse(
        answer=result["answer"],
        sources=result["sources"],
        confidence=result["confidence"],
        citations=result["citations"],
        access_denied_sources=result["access_denied_sources"]
    )


@app.get("/health")
async def health_check():
    return {"status": "healthy", "pipeline": "initialized"}


@app.get("/roles")
async def list_roles():
    """Returns all defined roles and their permissions."""
    return rbac_manager.get_all_roles()