import asyncio
import os

from aiogram import Bot,Dispatcher,F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton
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
    '/photo: показати символ каналу\n\n'
    'Просто напиши одну з цих команд, і я відповім.'
)
keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='Фото'), KeyboardButton(text='Допомога')]
    ],
    resize_keyboard=True
)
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

@dp.message()
async def no_command(message: Message):
    await  message.answer(HELP_TEXT)

async def main():
    await dp.start_polling(bot)



asyncio.run(main())