import asyncio
import os
import json

from aiogram import Bot,Dispatcher,F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, \
    InlineKeyboardButton, CallbackQuery
from aiogram.fsm.state import State,StatesGroup
from aiogram.fsm.context import FSMContext
from dotenv import load_dotenv


load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')

bot = Bot(token=TOKEN)
ADMIN_ID = int(os.getenv('ADMIN_ID'))
dp = Dispatcher()
HELP_TEXT = (
    'Я поки вмію небагато 🙂\n\n'
    'Мої команди:\n'
    '/start: привітатися зі мною\n'
    '/help: показати цей список\n'
    '/photo: показати символ каналу\n'
    '/rate: оцінка бота\n'
    '/apply: залишити заявку\n\n'
    'Просто напиши одну з цих команд, і я відповім.'
)
keyboard = ReplyKeyboardMarkup(
    keyboard=[
    [KeyboardButton(text='Фото'), KeyboardButton(text='Допомога')],
    [KeyboardButton(text='Оцінка бота'), KeyboardButton(text='Залишити заявку')]
    ],
    resize_keyboard=True
)

cancel_keyboard = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='Скасувати')]], resize_keyboard=True)
rate_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='👍 Так', callback_data='yes'),
         InlineKeyboardButton(text='👎 Ні', callback_data='no')]
    ]
)

def save_application(applications):
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(applications, f, ensure_ascii=False)

def load_application():
    try:
        with open('data.json', 'r', encoding='utf-8') as f:
            loaded = json.load(f)
    except FileNotFoundError:
        loaded = []
    return loaded

class Feedback(StatesGroup):
    waiting_reason = State()

class Application(StatesGroup):
    name = State()
    phone = State()
    comment = State()

@dp.message(F.text=='Скасувати')
async def cancel_handler(message:Message,state:FSMContext):
    await state.clear()
    await message.answer('Скасовано',reply_markup=keyboard)

@dp.message(Command('apply'))
@dp.message(F.text=='Залишити заявку')
async def apply_start (message:Message, state:FSMContext):
    await message.answer("Введіть ваше ім'я: ",reply_markup=cancel_keyboard)
    await state.set_state(Application.name)

@dp.message(Application.name)
async def get_name(message:Message, state:FSMContext):
    if message.text is None:
        await message.answer("Це не зовсім ім'я. \nНапишіть ще раз текстом")
        return
    await state.update_data(name=message.text)
    await message.answer('Введіть номер вашого телефону: ')
    await state.set_state(Application.phone)

@dp.message(Application.phone)
async def get_phone(message:Message,state:FSMContext):
    if message.text is None:
        await message.answer("Це не зовсім номер телефону. \nНапишіть номер текстом")
        return
    phone = message.text.strip()
    digits = phone.replace('+', '')
    if digits.isdigit() and 10 <= len(digits) <= 13:
        await state.update_data(phone=phone)
        await message.answer('Напишіть коментар до вашої заявки: ')
        await state.set_state(Application.comment)
    else:
        await message.answer('Це не схоже на номер.\nСпробуйте ще раз')

@dp.message(Application.comment)
async def get_comment(message:Message, state:FSMContext):
    if message.text is None:
        await message.answer("Це не зовсім коментар. \nНапишіть ще раз текстом")
        return
    await state.update_data(comment=message.text)
    data = await state.get_data()
    applications = load_application()
    applications.append(data)
    save_application(applications)
    user_request = f"Дякую!\nВаша заявка:\nім'я: {data['name']}\nтелефон: {data['phone']}\nкоментар: {data['comment']}\n"
    user_request_new = f"Нова заявка:\nім'я: {data['name']}\nтелефон: {data['phone']}\nкоментар: {data['comment']}\n"
    await  message.answer(user_request, reply_markup=keyboard)
    await bot.send_message(ADMIN_ID,f'{user_request_new}')

    await state.clear()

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