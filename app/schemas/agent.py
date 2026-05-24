from pydantic import BaseModel
from typing import Optional


class AgentCreate(BaseModel):
    agent_name: str
    display_name: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    website_url: Optional[str] = None
    docs_url: Optional[str] = None
    api_endpoint: Optional[str] = None
    twitter_url: Optional[str] = None
    github_url: Optional[str] = None
    discord_url: Optional[str] = None
    is_featured: bool = False
    owner_id: int = 0
