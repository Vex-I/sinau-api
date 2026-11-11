import aiosqlite


class DatabaseManager:
    def __init__(self, *, connection: aiosqlite.Connection) -> None:
        self.connection = connection

    async def add_log(
            self, user_id: int, subject: str, start_stamp: str
    ) -> int:
        """
        This funtion adds a study entry to the database.

        :param user_id: The requesting user ID.
        :param subject: The subject.
        :param start_stamp: The time stamp when the logging begins.
        """

        rows = await self.connection.execute(
            "SELECT id FROM logs WHERE server_id=? AND subject=? ORDER BY id DESC LIMIT 1",
            (
                user_id,
                subject,
            ),
        )
        async with rows as cursor:
            result = await cursor.fetchone()
            session_id = result[0] + 1 if result is not None else 1
            await self.connection.execute(
                "INSERT INTO logs(id, user_id, subject, start_stamp) VALUES (?, ?, ?, ?)",
                (
                    session_id,
                    user_id,
                    subject,
                    start_stamp,
                ),
            )
            await self.connection.commit()
            return session_id

    async def end_log(
            self, user_id: int, subject: str, end_stamp: str
    ) -> int:
        """
        This funtion updates a study entry on the database with the end stamp.

        :param user_id: The requesting user ID.
        :param subject: The subject.
        :param end_stamp: The time stamp when it's ended.
        """

        rows = await self.connection.execute(
            "SELECT id FROM logs WHERE user_id=? AND subject=? ORDER BY id DESC LIMIT 1",
            (
                user_id,
                subject,
            ),
        )

        async with rows as cursor:
            result = await cursor.fetchone()
            if (result is None):
                return 0
            else:
                session_id = result[0]
                await self .connection.execute(
                    "UPDATE logs SET end_stamp=? WHERE user_id=? AND subject=? AND id=?",
                    (
                        end_stamp,
                        user_id,
                        subject,
                        session_id,
                    ),
                )
                await self.connection.commit()
                return session_id

    async def remove_log(
            self, user_id: int, subject: str, session_id: int
    ) -> int:
        """
        This function deletes an entry from the database

        :param user_id: The requesting user ID.
        :param subject: The subject.
        :param session_id: The session to delete.
        """

        await self.connection.execute(
            "DELETE FROM logs WHERE id=? AND user_id=? AND subject=?",
            (
                session_id,
                user_id,
                subject,
            ),
        )
        await self.connection.commit()

        rows = await self.connection.execute(
            "SELECT COUNT(*) FROM logs WHERE user_id=? AND subject=?",
            (
                user_id,
                subject,
            ),
        )
        async with rows as cursor:
            result = await cursor.fetchone()
            return result[0] if result is not None else 0

    async def is_log_active(
        self, user_id: int, subject: str,
    ) -> int:
        rows = await self.connection.execute(
            "SELECT end_stamp FROM logs WHERE user_id=? AND server_id=? AND subject=? ORDER BY id DESC LIMIT 1",
            (
                user_id,
                subject,
            ),
        )
        async with rows as cursor:
            result = await cursor.fetchone()

            if result is None:
                return 0

            return 1 if result[0] is None else 0

    async def get_all_log(
            self, user_id: int, server_id: int,
    ) -> list:
        rows = await self.connection.execute(
            "SELECT id, user_id, server_id, subject, start_stamp, end_stamp FROM logs WHERE user_id=? AND server_id=? ORDER BY subject DESC, id DESC",
            (
                user_id,
                server_id,
            ),
        )

        async with rows as cursor:
            result = await cursor.fetchall()
            result_list = []
            for row in result:
                result_list.append(row)
            return result_list

    async def get_all_active_logs(
        self, user_id: int, server_id: int,
    ) -> list:
        rows = await self.connection.execute(
                "SELECT id, subject, start_stamp FROM logs WHERE user_id=? AND server_id=? AND end_stamp IS NULL",
                (
                    user_id,
                    server_id,
                ),
        )

        async with rows as cursor:
            result = await cursor.fetchall()
            result_list = []
            for row in result:
                result_list.append(row)
            return result_list

    async def get_all_log_by_subject(
            self, user_id: int, server_id: int, subject: str,
    ) -> list:
        rows = await self.connection.execute(
            "SELECT id, user_id, server_id, start_stamp, end_stamp FROM logs WHERE user_id=? AND server_id=? AND subject=? ORDER BY id DESC",
            (
                user_id,
                server_id,
                subject,
            ),
        )

        async with rows as cursor:
            result = await cursor.fetchall()
            result_list = []
            for row in result:
                result_list.append(row)
            return result_list

    async def get_total_time_by_subjects(
            self, user_id: int, server_id: int,
    ) -> list:
        rows = await self.connection.execute(
            "SELECT subject, SUM(unixepoch(end_stamp) - unixepoch(start_stamp)) "
            "AS duration FROM logs "
            "WHERE end_stamp IS NOT NULL AND user_id=? AND server_id=?"
            "GROUP BY subject ORDER BY duration DESC",
            (
                user_id,
                server_id
            )
        )

        async with rows as cursor:
            result = await cursor.fetchall()
            result_list = []
            for row in result:
                result_list.append(row)
            return result_list

    async def get_total_time_by_subjects_after_date(
            self, user_id: int, server_id: int, date: str,
    ) -> list:
        rows = await self.connection.execute(
            "SELECT subject, SUM(unixepoch(end_stamp) - unixepoch(start_stamp)) "
            "AS duration FROM logs "
            "WHERE end_stamp IS NOT NULL AND user_id=? AND server_id=?"
            "GROUP BY subject ORDER BY duration DESC",
            (
                user_id,
                server_id
            )
        )

        async with rows as cursor:
            result = await cursor.fetchall()
            result_list = []
            for row in result:
                result_list.append(row)
            return result_list

    async def add_user(
            self, username: str, password: str
    ) -> int:

        rows = await self.connection.execute(
            "SELECT id FROM users ORDER BY id DESC LIMIT 1"
        )
        async with rows as cursor:
            result = await cursor.fetchone()
            user_id = result[0] + 1 if result is not None else 1
            await self.connection.execute(
                "INSERT INTO users(id, username, password) VALUES (?, ?, ?)",
                (
                    user_id,
                    username,
                    password
                ),
            )
            await self.connection.commit()
            return user_id

