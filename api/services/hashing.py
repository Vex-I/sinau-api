import bcrypt


async def hash_password(password: str) -> str:
    return bcrypt.hashpw(password, 10)


async def compare_password(password: str, hashedPassword: str) -> bool:
    return bcrypt.checkpw(password, hashedPassword)
