from typing import Optional

from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.models.user import Base


class InviteRecord(Base):
    __tablename__ = "invite_record"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    inviter_id: Mapped[int] = mapped_column(Integer, ForeignKey("user.id"), nullable=False)
    invitee_id: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey("user.id"), nullable=True)
    invite_code: Mapped[str] = mapped_column(String(20), nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(20), default="pending")  # pending, joined, expired
    trial_days_reward: Mapped[int] = mapped_column(Integer, default=3)

    created_at = mapped_column(DateTime(timezone=True), server_default=func.now())
    completed_at = mapped_column(DateTime(timezone=True), nullable=True)
