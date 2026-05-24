from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from app.api.deps import get_async_session
from app.models.agent import AgentRegistry
from app.schemas.agent import AgentCreate

router = APIRouter()


@router.post("/")
async def create_agent(agent: AgentCreate, db: AsyncSession = Depends(get_async_session)):
    from sqlalchemy import insert
    import uuid

    stmt = insert(AgentRegistry).values(
        id=str(uuid.uuid4()),
        owner_id=agent.owner_id,
        agent_name=agent.agent_name,
        display_name=agent.display_name,
        description=agent.description,
        category=agent.category,
        website_url=agent.website_url,
        docs_url=agent.docs_url,
        api_endpoint=agent.api_endpoint,
        twitter_url=agent.twitter_url,
        github_url=agent.github_url,
        discord_url=agent.discord_url,
        is_featured=agent.is_featured,
    )
    result = await db.execute(stmt)
    await db.commit()
    return {"id": str(result.inserted_primary_key[0]), "agent_name": agent.agent_name, "message": "Agent registered"}


@router.get("/")
async def list_agents(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    category: Optional[str] = None,
    db: AsyncSession = Depends(get_async_session),
):
    query = select(AgentRegistry)
    if category:
        query = query.where(AgentRegistry.category == category)
    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    agents = result.scalars().all()
    return [
        {
            "id": a.id,
            "agent_name": a.agent_name,
            "display_name": a.display_name,
            "description": a.description,
            "category": a.category,
            "website_url": a.website_url,
            "twitter_url": a.twitter_url,
            "github_url": a.github_url,
            "view_count": a.view_count,
            "is_verified": a.is_verified,
            "is_featured": a.is_featured,
        }
        for a in agents
    ]


@router.get("/featured")
async def featured_agents(db: AsyncSession = Depends(get_async_session)):
    query = select(AgentRegistry).where(AgentRegistry.is_featured == True)
    result = await db.execute(query)
    agents = result.scalars().all()
    return [
        {
            "id": a.id,
            "agent_name": a.agent_name,
            "display_name": a.display_name,
            "category": a.category,
            "website_url": a.website_url,
            "description": a.description,
        }
        for a in agents
    ]


@router.get("/{agent_name}")
async def get_agent(agent_name: str, db: AsyncSession = Depends(get_async_session)):
    query = select(AgentRegistry).where(AgentRegistry.agent_name == agent_name)
    result = await db.execute(query)
    agent = result.scalar_one_or_none()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    # Increment view count
    from sqlalchemy import update
    stmt = update(AgentRegistry).where(AgentRegistry.agent_name == agent_name).values(view_count=AgentRegistry.view_count + 1)
    await db.execute(stmt)
    await db.commit()

    return {
        "id": agent.id,
        "agent_name": agent.agent_name,
        "display_name": agent.display_name,
        "description": agent.description,
        "category": agent.category,
        "website_url": agent.website_url,
        "docs_url": agent.docs_url,
        "api_endpoint": agent.api_endpoint,
        "twitter_url": agent.twitter_url,
        "github_url": agent.github_url,
        "discord_url": agent.discord_url,
        "view_count": agent.view_count + 1,
        "is_verified": agent.is_verified,
    }


@router.post("/{agent_name}/click")
async def track_click(agent_name: str, db: AsyncSession = Depends(get_async_session)):
    from sqlalchemy import update
    stmt = update(AgentRegistry).where(AgentRegistry.agent_name == agent_name).values(click_count=AgentRegistry.click_count + 1)
    await db.execute(stmt)
    await db.commit()
    return {"status": "ok"}
