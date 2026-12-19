import asyncio
import os

from aiogram import Bot,Dispatcher,F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.fsm.state import State,StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.utils import keyboard
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')

bot = Bot(token=TOKEN)
ADMIN_ID = int(os.getenv('ADMIN_ID'))
dp = Dispatcher()

keyboard =ReplyKeyboardMarkup(
    keyboard=[
    [KeyboardButton (text='name')]],
resize_keyboard=True
)

class Appl(StatesGroup):
    name = State()

@dp.message(Command('name'))
async def name_button(message:Message,state:FSMContext):
    await message.answer('Як вас звати? ')
    await state.set_state(Appl.name)

@dp.message(Appl.name)
async def name1_Button(message:Message, state:FSMContext):
    await message.answer(f'Приємно познайомитися {message.text}')
    await state.clear()