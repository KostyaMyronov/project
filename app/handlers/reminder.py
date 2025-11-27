import asyncio
from localization import lang
from get_user_lang import user_lang
from app.handlers.create_bot import dp
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from datetime import datetime
from aiogram import types, F

class Reg(StatesGroup):
    remind = State()

@dp.message(F.text == lang[user_lang]['reminder'])
async def set_reminder(message: types.Message, state: FSMContext):
    await message.answer(text=lang[user_lang]['reminder_message'])
    await state.set_state(Reg.remind)

@dp.message(Reg.remind)
async def handle_message(message, state: FSMContext):
    user = message.text.split(' | ')
    try:
        reminder_datetime = datetime.strptime(
            user[0],
        '%Y-%m-%d %H:%M'
        )

        await asyncio.sleep((reminder_datetime - datetime.now()).total_seconds())

        await message.answer(
            text=lang[user_lang]['reminder_remind'],
            reply_parameters=types.ReplyParameters(message_id=message.message_id)
        )
        await state.clear()

    except ValueError:
        await message.answer(text=lang[user_lang]['reminder_error'])