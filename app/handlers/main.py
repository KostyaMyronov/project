from app.handlers.create_bot import dp
from aiogram.filters import Command
from aiogram import types
from localization import lang
from get_user_lang import user_lang

@dp.message(Command(commands=['start']))
async def main_func(message: types.Message):
    user = message.answer(
        text=lang[user_lang]['hello'],
        reply_markup=keyboard()
    )

    await user

#keyboard
def keyboard():
    buttons = types.ReplyKeyboardMarkup(
        resize_keyboard=True,
        keyboard=[
            [types.KeyboardButton(text=lang[user_lang]['game']), types.KeyboardButton(text=lang[user_lang]['reminder'])],
            [types.KeyboardButton(text=lang[user_lang]['factorial'])]
        ]
    )
    return buttons