#!/usr/bin/env bash
# ============================================================
# Agent Nav — Backend Deploy Script
# Usage: bash deploy.sh
# ============================================================
set -euo pipefail

echo "🚀 Agent Nav Backend Deploy"
echo ""

# 1. Install dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 2. Run database migration
echo "🗄️  Initializing database..."
python -c "
from app.models.user import Base
from app.api.deps import async_engine
import asyncio

async def init():
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await async_engine.dispose()

asyncio.run(init())
"

echo ""
echo "✅ Database ready. Deploy to Render or Fly.io."
echo ""
echo "   Render:  connect this repo, set start command to:"
echo "            uvicorn app.main:app --host 0.0.0.0 --port \$PORT"
echo ""
echo "   Required env vars (in Render dashboard):"
echo "   - SECRET_KEY: <generate a random string>"
echo "   - DATABASE_URL: sqlite:///./data/agent_nav.db"
echo "   - GITHUB_CLIENT_ID: (optional)"
echo "   - GITHUB_CLIENT_SECRET: (optional)"
