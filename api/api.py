import aiosqlite
from fastapi import FastAPI
from database import DatabaseManager
import logging
import os


app = FastAPI(debug=True, title="SinauAPI")



class Main:
    def __init__(self) -> None:
        self.database = None
        self.logger = logging.getLogger("Sinau")
        self.app = None

    async def init_db(self) -> None:
        async with aiosqlite.connect(
            f"{os.path.realpath(os.path.dirname(__file__))}/database/database.db"
        ) as db:
            with open(
                f"{os.path.realpath(os.path.dirname(__file__))}/database/schema.sql",
                encoding = "utf-8"
            ) as file:
                await db.executescript(file.read())
            await db.commit()

    async def setup(self) -> None:
        await self.init_db()
        self.database = DatabaseManager(
            connection=await aiosqlite.connect(
                f"{os.path.realpath(os.path.dirname(__file__))}/database/database.db"
            )
        )
        self.app = app

