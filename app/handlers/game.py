from aiogram.fsm.context import FSMContext
import random
from app.handlers.create_bot import dp
from aiogram.fsm.state import StatesGroup, State
from aiogram import types, F
from app.handlers.main import main_func
from localization import lang
from get_user_lang import user_lang

lst_img = ['paper.png', 'scissors.png', 'rock.png',]

player = lang[user_lang]['player']
bot = lang[user_lang]['bot']
draw = lang[user_lang]['draw']

dct_result = {
    player: 0,
    bot: 0,
    draw: 0
}

class Reg(StatesGroup):
    choice = State()

rock = lang[user_lang]['rock']
paper = lang[user_lang]['paper']
scissors = lang[user_lang]['scissors']
stop = lang[user_lang]['stop']

@dp.message(F.text == lang[user_lang]['game'])
async def game(message: types.Message, state: FSMContext):
    buttons = types.ReplyKeyboardMarkup(
        resize_keyboard=True,
        keyboard=[
            [types.KeyboardButton(text=paper)],
            [types.KeyboardButton(text=scissors)],
            [types.KeyboardButton(text=rock)],
            [types.KeyboardButton(text=stop)]
        ]
    )

    await state.set_state(Reg.choice)
    await state.update_data(dct_result=dct_result)
    await message.answer(text=lang[user_lang]['choose'], reply_markup=buttons)

@dp.message(Reg.choice)
async def game_result(message: types.Message, state: FSMContext):
    if message.text == stop:
        await state.clear()
        await message.answer(text=f'{lang[user_lang]["result"]}: {dct_result}')
        await main_func(message)
        dct_result[player] = 0
        dct_result[bot] = 0
        dct_result[draw] = 0
        return
    elif message.text not in [rock, paper, scissors]:
        await message.answer(text=lang[user_lang]['error'])
        await game(message, state)
        return

    bot_choice = str(random.choice([rock, paper, scissors]))

    if bot_choice == scissors and message.text == rock or \
       bot_choice == paper and message.text == scissors or \
       bot_choice == rock and message.text == paper:
        dct_result[player] += 1
    elif bot_choice == message.text:
        dct_result[draw] += 1
    else:
        dct_result[bot] += 1

    await message.answer(text=f'{lang[user_lang]["bot"]}: {bot_choice}, {dct_result}')
