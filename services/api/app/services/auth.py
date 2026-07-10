from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import create_access_token, hash_password, verify_password
from app.models.base import Role, User


async def register_user(db: AsyncSession, email: str, full_name: str, password: str, role: str) -> User:
    result = await db.execute(select(User).options(selectinload(User.role)).where(User.email == email))
    existing = result.scalar_one_or_none()
    if existing:
        return existing

    role_result = await db.execute(select(Role).where(Role.name == role))
    role_obj = role_result.scalar_one_or_none()
    if role_obj is None:
        role_obj = Role(name=role, permissions={})
        db.add(role_obj)
        await db.flush()

    user = User(
        email=email,
        full_name=full_name,
        hashed_password=hash_password(password),
        role_id=role_obj.id,
    )
    db.add(user)
    await db.commit()
    result = await db.execute(select(User).options(selectinload(User.role)).where(User.id == user.id))
    user = result.scalar_one()
    return user


async def authenticate_user(db: AsyncSession, email: str, password: str) -> User | None:
    result = await db.execute(select(User).options(selectinload(User.role)).where(User.email == email))
    user = result.scalar_one_or_none()
    if user is None or not verify_password(password, user.hashed_password):
        return None
    return user


def issue_token(user: User, role_name: str | None) -> str:
    return create_access_token(subject=user.email, roles=[role_name] if role_name else [])
