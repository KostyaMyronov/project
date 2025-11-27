from app.handlers.create_bot import dp, bot
import logging
import sqlite3
import asyncio
from app.config_reader import load_config

logger = logging.getLogger(__name__)

async def main():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(name)s - %(message)s'
    )

    logger.error('Starting bot')
    config = load_config('config/bot.ini')
    conn = sqlite3.connect(config['bot']['way'])
    cur = conn.cursor()
    cur.execute(
        '''CREATE TABLE IF NOT EXISTS "users" (
            "user_chat_id" INTEGER, 
            "lang" TEXT, 
            "new_reminder" INTEGER,
            "reminder_id" INTEGER,
            PRIMARY KEY("user_chat_id"))'''
    )

    await dp.start_polling(bot)

if '__main__' == __name__:
    asyncio.run(main())