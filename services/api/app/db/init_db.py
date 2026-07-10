from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password
from app.models.base import Role, UserRole
from app.models.base import User


DEFAULT_ADMIN_EMAIL = "admin@visiontrack.ai"
DEFAULT_ADMIN_PASSWORD = "VisionTrack123!"


async def seed_roles(session: AsyncSession) -> None:
    existing = await session.execute(select(Role))
    if existing.scalars().first() is not None:
        return

    for role_name in (UserRole.admin, UserRole.investigator, UserRole.viewer):
        session.add(Role(name=role_name.value, permissions={"dashboard": True}))

    await session.commit()


async def seed_demo_admin(session: AsyncSession) -> None:
    existing = await session.execute(select(User).where(User.email == DEFAULT_ADMIN_EMAIL))
    if existing.scalar_one_or_none() is not None:
        return

    role_result = await session.execute(select(Role).where(Role.name == UserRole.admin.value))
    role = role_result.scalar_one_or_none()
    if role is None:
        return

    session.add(
        User(
            email=DEFAULT_ADMIN_EMAIL,
            full_name="VisionTrack Admin",
            hashed_password=hash_password(DEFAULT_ADMIN_PASSWORD),
            role_id=role.id,
        )
    )
    await session.commit()
