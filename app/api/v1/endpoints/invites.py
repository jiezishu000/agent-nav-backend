import random
import string
import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select, insert, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_async_session
from app.models.invite import InviteRecord
from app.models.user import User

router = APIRouter()


def generate_invite_code(length=8):
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=length))


@router.post("/generate")
async def generate_invite_link(
    user_id: int,
    db: AsyncSession = Depends(get_async_session),
):
    """Generate an invite link for a user"""
    code = generate_invite_code()
    record_id = str(uuid.uuid4())

    stmt = insert(InviteRecord).values(
        id=record_id,
        inviter_id=user_id,
        invite_code=code,
        status="pending",
        trial_days_reward=3,
    )
    await db.execute(stmt)
    await db.commit()

    return {
        "invite_code": code,
        "invite_url": f"https://agent-nav.vercel.app/?ref={code}",
        "trial_days_reward": 3,
        "message": "Share this link. Every friend who joins gives you +3 days free trial.",
    }


@router.post("/claim")
async def claim_invite(
    invite_code: str,
    new_user_id: int,
    db: AsyncSession = Depends(get_async_session),
):
    """Claim an invite code when a new user registers"""
    # Atomic claim: update only if still pending, returns affected rows
    stmt = (
        update(InviteRecord)
        .where(
            InviteRecord.invite_code == invite_code,
            InviteRecord.status == "pending",
        )
        .values(
            status="joined",
            invitee_id=new_user_id,
            completed_at=datetime.now(timezone.utc),
        )
    )
    result = await db.execute(stmt)

    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Invalid or expired invite code")

    # Read back to get inviter_id
    query = select(InviteRecord).where(InviteRecord.invite_code == invite_code)
    invite = (await db.execute(query)).scalar_one()

    # Reward the inviter: +3 trial days
    stmt_inviter = (
        update(User)
        .where(User.id == invite.inviter_id)
        .values(
            trial_days=User.trial_days + 3,
            invite_count=User.invite_count + 1,
        )
    )
    await db.execute(stmt_inviter)

    # Reward the new user: +7 trial days
    stmt_invitee = (
        update(User)
        .where(User.id == new_user_id)
        .values(trial_days=User.trial_days + 7)
    )
    await db.execute(stmt_invitee)

    await db.commit()

    return {
        "success": True,
        "inviter_reward": "+3 days",
        "your_reward": "+7 days starter trial",
        "message": "Welcome! You now have 7 days free trial.",
    }


@router.get("/stats/{user_id}")
async def get_invite_stats(
    user_id: int,
    db: AsyncSession = Depends(get_async_session),
):
    """Get invite stats for a user"""
    # Count invites
    query = (
        select(InviteRecord)
        .where(
            InviteRecord.inviter_id == user_id,
        )
    )
    result = await db.execute(query)
    invites = result.scalars().all()

    total = len(invites)
    joined = sum(1 for i in invites if i.status == "joined")
    pending = sum(1 for i in invites if i.status == "pending")

    return {
        "total_invites": total,
        "joined": joined,
        "pending": pending,
        "total_reward_days": joined * 3,
    }
