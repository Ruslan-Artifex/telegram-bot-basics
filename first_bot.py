import asyncio
import os

from aiogram import Bot,Dispatcher,F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.fsm.state import State,StatesGroup
from aiogram.fsm.context import FSMContext
from dotenv import load_dotenv


load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')

bot = Bot(token=TOKEN)
dp = Dispatcher()
HELP_TEXT = (
    'Я поки вмію небагато 🙂\n\n'
    'Мої команди:\n'
    '/start: привітатися зі мною\n'
    '/help: показати цей список\n'
    '/photo: показати символ каналу\n'
    '/rate: оцінка бота\n\n'
    'Просто напиши одну з цих команд, і я відповім.'
)
keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='Фото'), KeyboardButton(text='Допомога'), KeyboardButton(text='Оцінка бота')]
    ],
    resize_keyboard=True
)
rate_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='👍 Так', callback_data='yes'),
         InlineKeyboardButton(text='👎 Ні', callback_data='no')]
    ]
)

class Feedback(StatesGroup):
    waiting_reason = State()


@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(f'Привіт {message.from_user.first_name}!',reply_markup=keyboard)

@dp.message(Command('help'))
@dp.message(F.text == 'Допомога')
async def help_handler(message: Message):
    await message.answer(HELP_TEXT)

@dp.message(Command('photo'))
@dp.message(F.text=='Фото')
async def photo_handler(message:Message):
    photo = FSInputFile('racon.jpg')
    await message.answer_photo(photo,caption='Дивися це символ цього прекрасного каналу!)' )

@dp.callback_query(F.data=='yes')
async def yes_handler(callback: CallbackQuery):
    await callback.message.answer('Дякую! 🔥')
    await callback.answer()

@dp.callback_query(F.data=='no')
async def no_handler(callback:CallbackQuery, state:FSMContext):
    await callback.message.answer('Шкода, що саме не так?')
    await state.set_state(Feedback.waiting_reason)
    await callback.answer()

@dp.message(Command('rate'))
@dp.message(F.text=='Оцінка бота')
async def rate_handler(message:Message):
    await message.answer('Тобі подобається цей бот?', reply_markup=rate_keyboard)

@dp.message(Feedback.waiting_reason)
async def get_reason(message: Message, state: FSMContext):
    await message.answer('Дякую! 🔥')
    print(message.text)
    await state.clear()

@dp.message()
async def no_command(message: Message):
    await  message.answer(HELP_TEXT)

async def main():
    await dp.start_polling(bot)



asyncio.run(main())