import asyncio
from app.handlers.create_bot import dp
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from datetime import datetime
from aiogram import types, F

class Reg(StatesGroup):
    remind = State()

@dp.message(F.text == 'Reminder')
async def set_reminder(message: types.Message, state: FSMContext):
    await message.answer(
        text='When do you want to reminder? Enter time in format: YYYY-MM-DD HH:MM | task'
    )
    await state.set_state(Reg.remind)

@dp.message(Reg.remind)
async def handle_message(message, state: FSMContext):
    user = message.text.split(' | ')
    try:
        reminder_datetime = datetime.strptime(
            user[0],
        '%Y-%m-%d %H:%M'
        )
        if reminder_datetime < datetime.now():
            await message.answer(
                text='Remind',
                reply_parameters=types.ReplyParameters(message_id=message.message_id)
            )
        await state.clear()

    except ValueError:
        await message.answer(text='Error')