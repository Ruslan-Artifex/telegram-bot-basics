import asyncio
import os

from aiogram import Bot,Dispatcher,F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from dotenv import load_dotenv


load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')

bot = Bot(token=TOKEN)
dp = Dispatcher()


keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='Фото'), KeyboardButton(text='Допомога'), KeyboardButton(text='Оцінка бота')]
    ],
    resize_keyboard=True

keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='так', callback_data='yes'),
        InlineKeyboardButton(text='ні',callback_data='no')]
        ]

)

@dp.callback_query(F.data == 'yes')
async def rate(callbak:CallbackQuery):
    await callbak.message.answer('Дякую')
    await callbak.answer()
@dp.message(Command('rate'))
@dp.message(F.text=='Оцінка бота')
async def rate_handler(message:Message):
    await message.answer('Тобі подобається цей бот?', reply_markup=rate_keyboard)
async def main():
    await dp.start_polling(bot)

asyncio.run(main())