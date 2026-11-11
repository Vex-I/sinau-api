from fastapi import HTTPException
from database import is_existing_user, add_user, get_hashed_password
from services.hashing import hash_password, compare_password


class UserCreate:
    username: str
    password: str


async def register(data: UserCreate):
    cond = await is_existing_user(data.username)
    if cond:
        raise HTTPException(
                status_code=400,
                detail='A user with the username already exists.'
        )

    data.password = hash_password(data.password)
    user = await add_user(data)

    if user is None:
        raise HTTPException(
                status_code=501,
                detail='Failed to create user.'
        )
    return user


# Gives a short-lived admin token
async def login(data):
    """
    Creates a short-lived admin token (1 hour)
    """
    cond1 = await is_existing_user(data.username)
    if not cond1:
        raise HTTPException(
                status_code=400,
                detail='A user with the username does not exists.'
        )

    hashedPassword = get_hashed_password(data.username)
    cond2 = compare_password(data.password, hashedPassword)
    if not cond2:
        raise HTTPException(
                status_code=400,
                detail='Incorrect username or password.'
        )
    # Create token


async def create_token(data):
    """
    Creates a token with a given specification. This will allow users to create
    token with a given expiration date, permanent token, and specific
    permissions (admin, user or read only)
    """


async def view_token(data):
    """
    Allows the user to view their created token, along with their expiration
    date and permissions.
    """


async def revoke_token(data):
    """
    Revoke a token created by this user.
    """
