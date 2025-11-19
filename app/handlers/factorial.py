from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command
from aiogram import types
from app.handlers.create_bot import dp

class Reg(StatesGroup):
    wanted_factorial = State()

@dp.message(Command(commands=['factorial']))
async def factorial(message: types.Message):
    markup = types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text='Count factorial', callback_data='factorial')]
    ]
    )
    await message.answer(text='Click to process', reply_markup=markup)

@dp.callback_query()
async def callback(call, state: FSMContext):
    await state.set_state(Reg.wanted_factorial)
    await call.message.answer(text='Enter number')

@dp.message(Reg.wanted_factorial)
async def solve(message: types.Message, state: FSMContext):
    factorial = 1
    try:
        if int(message.text) >= 1:
            for i in range(1, int(message.text) + 1):
                factorial *= i
            await message.answer(f'!{message.text} = {factorial}')
        else:
            await message.answer(f'Number must be natual')
    except ValueError:
        await message.answer(f'Number must be natual')

    await state.clear()