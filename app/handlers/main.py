from app.handlers.create_bot import dp
from aiogram.filters import Command
from aiogram import types
from app.localization import lang

@dp.message(Command(commands=['start']))
async def main_func(message: types.Message):
    user = message.answer(
        text='Hello!',
        reply_markup=keyboard()
    )

    await user

#keyboard
def keyboard():
    buttons = types.ReplyKeyboardMarkup(
        resize_keyboard=True,
        keyboard= [[types.KeyboardButton(text='Game')], [types.KeyboardButton(text='Reminder')]]
    )
    return buttons