from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram import types, F
from app.handlers.create_bot import dp
from localization import lang
from get_user_lang import user_lang

class Reg(StatesGroup):
    wanted_factorial = State()

@dp.message(F.text == lang[user_lang]['factorial'])
async def factorial(message: types.Message):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text=lang[user_lang]['count_factorial'], callback_data='factorial')]
    ]
    )
    await message.answer(text=lang[user_lang]['click_to_process_factorial'], reply_markup=markup)

@dp.callback_query()
async def callback(call, state: FSMContext):
    await state.set_state(Reg.wanted_factorial)
    await call.message.answer(text=lang[user_lang]['enter_number'])

@dp.message(Reg.wanted_factorial)
async def solve(message: types.Message, state: FSMContext):
    factorial = 1
    try:
        if int(message.text) >= 1:
            for i in range(1, int(message.text) + 1):
                factorial *= i
            await message.answer(f'!{message.text} = {factorial}')
        else:
            await message.answer(text=lang[user_lang]['number_must_be_natural'])
    except ValueError:
        await message.answer(text=lang[user_lang]['number_must_be_natural'])

    await state.clear()