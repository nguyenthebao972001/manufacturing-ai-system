import asyncio

from sqlalchemy import text

from backend.app.core.database import engine


async def main():
    async with engine.begin() as conn:
        result = await conn.execute(text("SELECT version();"))
        print(result.scalar())


if __name__ == "__main__":
    asyncio.run(main())