from aiogram.fsm.context import FSMContext
import random
from app.handlers.create_bot import dp
from aiogram.fsm.state import StatesGroup, State
from aiogram import types, F
from app.handlers.main import main_func

lst_img = [
    'paper.png', 'scissors.png', 'rock.png',
    'scissors.png', 'rock.png', 'paper.png',
    'rock.png', 'paper.png', 'scissors.png'
]

dct_result = {
    'player': 0,
    'bot': 0,
    'draw': 0
}

class Reg(StatesGroup):
    choice = State()

@dp.message(F.text == 'Game')
async def game(message: types.Message, state: FSMContext):
    buttons = types.ReplyKeyboardMarkup(
        resize_keyboard=True,
        keyboard= [
            [types.KeyboardButton(text='paper')],
            [types.KeyboardButton(text='scissors')],
            [types.KeyboardButton(text='rock')],
            [types.KeyboardButton(text='stop')]
        ]
    )

    await state.set_state(Reg.choice)
    await message.answer(text='Choose', reply_markup=buttons)

@dp.message(Reg.choice)
async def game_result(message: types.Message, state: FSMContext):
    if message.text == 'stop':
        await message.answer(text=f'result: {dct_result}')
        await main_func(message)
        await state.clear()
        return
    elif message.text not in ['paper', 'scissors', 'rock']:
        await message.answer(text='Invalid choice please try again!')
        await game(message, state)
        return

    bot_choice = str(random.choice(lst_img))

    botcheck_choice = bot_choice.removesuffix('.png')

    if botcheck_choice == 'scissors' and message.text == 'rock' or \
        botcheck_choice == 'paper' and message.text == 'scissors' or \
        botcheck_choice == 'rock' and message.text == 'paper':
        dct_result['player'] += 1
    elif botcheck_choice == message.text:
        dct_result['draw'] += 1
    else:
        dct_result['bot'] += 1
    await message.answer(text=f'bot: {botcheck_choice}, {dct_result}')