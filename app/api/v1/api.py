from fastapi import APIRouter

from app.api.v1.endpoints import agents, invites

api_router = APIRouter()
api_router.include_router(agents.router, prefix="/agents", tags=["agents"])
api_router.include_router(invites.router, prefix="/invites", tags=["invites"])
