from aiogram import Dispatcher, types, Bot, F
import asyncio
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.types import ReplyKeyboardMarkup,KeyboardButton, ReplyKeyboardRemove,InlineKeyboardButton,InlineKeyboardMarkup
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
import random
from datetime import datetime


bot=Bot(token="8148747843:AAErUoeD1pHV837ZB8a7boXMBuhXNp-k7Mg")
dp=Dispatcher(storage=MemoryStorage())

user_coin={}

royxatdanotish=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Ro'yxatdan o'tish", callback_data='Reg')]
    ]
)
menu_button=ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Daily task'),
            KeyboardButton(text="Daily bonus")
        ],
        [
            KeyboardButton(text='Coin'),
            KeyboardButton(text="Marketplace")
        ]
    ],resize_keyboard=True
)
dasturlash_tili=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='PYTHON',callback_data='python')],
        [InlineKeyboardButton(text='JavaScript',callback_data="javascript")],
        [InlineKeyboardButton(text='C++',callback_data="c++")],
    ]
)
vazifa_turi=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Test",callback_data='test')],
        [InlineKeyboardButton(text="savol-javob",callback_data='savol')],
        [InlineKeyboardButton(text="Kod",callback_data='code')],
    ]
)
kundalik_vazifalar=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='1-day',callback_data='one'),
            InlineKeyboardButton(text='2-day',callback_data='two'),
            InlineKeyboardButton(text='3-day',callback_data='three'),
            InlineKeyboardButton(text='4-day',callback_data='four'),
        ]
    ]
)
first_day_test=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='A)Dennis Ritchie',callback_data='false'),
            InlineKeyboardButton(text='B)Guido van Rossum',callback_data='t1')
        ],
        [
            InlineKeyboardButton(text='C)James Gosling',callback_data='false'),
            InlineKeyboardButton(text='D)Bjarne Stroustrup',callback_data='false'),
        ]
        ]
)
first_day_test2=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='A)list',callback_data='false'),
            InlineKeyboardButton(text='B)set',callback_data='false')
        ],
        [
            InlineKeyboardButton(text='C)tuple',callback_data='t2'),
            InlineKeyboardButton(text='D)dict',callback_data='false'),
        ]
        ]
)
first_day_test3=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='A)error',callback_data='false'),
            InlineKeyboardButton(text='B)false',callback_data='t3')
        ],
        [
            InlineKeyboardButton(text='C)true',callback_data='false'),
            InlineKeyboardButton(text='D)none',callback_data='false'),
        ]
        ]
)
first_day_test4=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='A)pop',callback_data='t4'),
            InlineKeyboardButton(text='B)clear',callback_data='false')
        ],
        [
            InlineKeyboardButton(text='C)remove',callback_data='false'),
            InlineKeyboardButton(text='D)delete',callback_data='false'),
        ]
        ]
)
first_day_test5=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='A)3.33333',callback_data='false'),
            InlineKeyboardButton(text='B)4',callback_data='false')
        ],
        [
            InlineKeyboardButton(text='C)1',callback_data='false'),
            InlineKeyboardButton(text='D)3',callback_data='t5'),
        ]
        ]
)
contactt=ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Phone number",request_contact=True)
        ]
    ],resize_keyboard=True
)
tasdiqlash=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Tasdiqlash",callback_data='tasdiqlash')]
    ]
)
marketplace=ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Playstation5🎮"),
            KeyboardButton(text="Poster🖼"),
            KeyboardButton(text="Forma⚽️")
        ],
        [
            KeyboardButton(text="Telegram premium🌟"),
            KeyboardButton(text="Quloqchin🎧"),
            KeyboardButton(text="Kitob📚"),
        ]
    ],resize_keyboard=True
)
sotib_olish1=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Sotib olish",callback_data="b1")],
        [InlineKeyboardButton(text="orqaga",callback_data="back")],
    ]
)
sotib_olish2=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Sotib olish",callback_data="b2")],
        [InlineKeyboardButton(text="orqaga",callback_data="back")],
    ]
)
sotib_olish3=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Sotib olish",callback_data="b3")],
        [InlineKeyboardButton(text="orqaga",callback_data="back")],
    ]
)
sotib_olish4=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Sotib olish",callback_data="b4")],
        [InlineKeyboardButton(text="orqaga",callback_data="back")],
    ]
)
sotib_olish5=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Sotib olish",callback_data="b5")],
        [InlineKeyboardButton(text="orqaga",callback_data="back")],
    ]
)
sotib_olish6=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Sotib olish",callback_data="b6")],
        [InlineKeyboardButton(text="orqaga",callback_data="back")],
    ]
)
class Reg(StatesGroup):
    name=State()
    surename=State()
    number=State()
@dp.message(CommandStart())
async def start_handler(msg:Message):
    await msg.answer("Bu botdan foydalanish uchun oldin ro'yxatdan o'ting",reply_markup=royxatdanotish)

@dp.callback_query(F.data=='Reg')
async def reg_handler(call:CallbackQuery, state:FSMContext):
    await call.message.answer("Ism kiriting")
    await state.set_state(Reg.name)
    await call.answer()

@dp.message(Reg.name)
async def reg_handler(msg:Message,state:FSMContext):
    await state.update_data(name=msg.text)
    await msg.answer("Familyangizni kiriting")
    await state.set_state(Reg.surename)

@dp.message(Reg.surename)
async def reg_handler(msg:Message,state:FSMContext):
    await state.update_data(surename=msg.text)
    await msg.answer("Telefon raqam",reply_markup=contactt)
    await state.set_state(Reg.number)

@dp.message(Reg.number)
async def reg_handler(msg:Message,state:FSMContext):
    await state.update_data(number=msg.contact.phone_number)
    data= await state.get_data()
    await msg.answer(f"Ro'yxatdan o'tish yakunlandi\nBerilgan ma'lumotlarni tasdiqlaysizmi?\n Ism: {data['name']}\nFamilya: {data['surename']}\nTelefon raqam: {data['number']}",reply_markup=tasdiqlash)
    await state.clear()

@dp.callback_query(F.data=='tasdiqlash')
async def tasdiq(call:CallbackQuery):
    await call.message.answer("Ro'yxatdan o'tish yakunlandi",reply_markup=menu_button)
    await call.answer()

@dp.message(F.text=='Daily task')
async def daily_handler(msg:Message):
    await msg.answer("Qaysi dasturlash tilida vazifa bajarasiz",reply_markup=dasturlash_tili)

@dp.callback_query(F.data=='python')
async def python_handler(call:CallbackQuery):
    await call.message.answer("Tanlang!",reply_markup=vazifa_turi)
    await call.answer()

@dp.callback_query(F.data=='test')
async def test_handler(call:CallbackQuery):
    await call.message.answer("Test yechishga tayyormisiz",reply_markup=kundalik_vazifalar)
    await call.answer()

@dp.callback_query(F.data=='one')
async def test_handler(call:CallbackQuery):
    await call.message.answer("1. Python dasturlash tili kim tomonidan yaratilgan?",reply_markup=first_day_test)
    await call.answer()

@dp.callback_query(F.data)
async def true_handler(call:CallbackQuery):
    data=call.data 
    if data=='t1':
        await call.message.answer("To'gri javob✅\n2.Pythonda qaysi ma'lumot turi o'zgarmas (immutable) hisoblanadi?",reply_markup=first_day_test2)
    elif data=='t2':
        await call.message.answer("To'gri javob✅\n3.Quyidagi kod natijasi nima bo'ladi?\n print(bool(0))",reply_markup=first_day_test3) 
    elif data=='t3':
        await call.message.answer("To'gri javob✅\n4.Ro'yxatning oxirgi elementini o'chirib, uni qaytaradigan metod qaysi?",reply_markup=first_day_test4)
    elif data=='t4':
        await call.message.answer("To'gri javob✅\n5.Quyidagi kod nima chiqaradi?\nprint(10 // 3)",reply_markup=first_day_test5)
    elif data=='t5':
        await call.message.answer("To'g'ri javob✅")
        user_id=call.from_user.id
        user_coin[user_id] = user_coin.get(user_id, 0) + 20
        await call.message.answer("Kunlik test yakunlandi va sizga 20🪙 qo'shildi,shunday davom eting")
    elif data=='false':
        await call.message.answer("xato javob berdingiz, Qayta urinib ko'ring \n1. Python dasturlash tili kim tomonidan yaratilgan?",reply_markup=first_day_test)
    await call.answer()

@dp.message(F.text=='Coin')
async def coin_handler(msg:Message):
    balance = user_coin.get(msg.from_user.id, 0)
    await msg.answer(f"Sizning balansingiz: {balance}🪙")

bonus_olganlar = {}
@dp.message(F.text == 'Daily bonus')
async def bonus_handler(msg: Message):
    user_id = msg.from_user.id
    bugun = datetime.now().date()
    if user_id in bonus_olganlar and bonus_olganlar[user_id] == bugun:
        await msg.answer("Siz bugungi bonusni olib bo'ldingiz!")
    else:
        bonus = random.randint(5, 15)
        user_coin[user_id] = user_coin.get(user_id, 0)+bonus
        bonus_olganlar[user_id] = bugun
        await msg.answer(f"Tabriklaymiz!\n Bugun sizga {bonus}🪙 berildi!\n Hozirgi balans: {user_coin[user_id]}🪙")
        
@dp.message(F.text=="Marketplace")      
async def market(msg:Message):
    await msg.answer("Nima xarid qilmoqchisiz?",reply_markup=marketplace)

@dp.message(F.text=="Playstation5🎮") 
async def photo_handler(msg:Message):
    rasm=types.FSInputFile('Playstation.jpg')
    await msg.answer_photo(photo=rasm,caption="Playstation5🎮\n Narxi:10000 coin🪙\n joystick:2\nGame:50",reply_markup=sotib_olish1)

@dp.message(F.text=="Poster🖼") 
async def photo_handler(msg:Message):
    rasm=types.FSInputFile('poster.jpg')
    await msg.answer_photo(photo=rasm,caption="Poster🖼\n Narxi:1000 coin🪙\ntypes:\nRonaldo\nBmw\nTabiat\nReal Madrid\nSamarqand",reply_markup=sotib_olish2)

@dp.message(F.text=="Forma⚽️") 
async def photo_handler(msg:Message):
    rasm=types.FSInputFile('Forma.jpg')
    await msg.answer_photo(photo=rasm,caption="Forma⚽️\n Narxi:3000 coin🪙\nReal Madrid 2017\nFenerbahce 2026\nMilan 2007\nManchester united 2008",reply_markup=sotib_olish3)

@dp.message(F.text=="Telegram premium🌟") 
async def photo_handler(msg:Message):
    rasm=types.FSInputFile('Premium.jpg')
    await msg.answer_photo(photo=rasm,caption="Telegram premium🌟\n Narxi:3200 coin🪙",reply_markup=sotib_olish4)

@dp.message(F.text=="Quloqchin🎧") 
async def photo_handler(msg:Message):
    rasm=types.FSInputFile('airpods.jpg')
    await msg.answer_photo(photo=rasm,caption="Airpods max\nNarxi:3500coin🪙",reply_markup=sotib_olish5)

@dp.message(F.text=="Kitob📚") 
async def photo_handler(msg:Message):
    rasm=types.FSInputFile('book.jpg')
    await msg.answer_photo(photo=rasm,caption="Kitob📚\n Narxi:1000-2000coin🪙",reply_markup=sotib_olish6)

@dp.callback_query(F.data)
async def handler(call:CallbackQuery):
    data=call.data
    if data=='b1':
        await call.message.answer("Sotib olindi\nTez orada siz bilan bo'g'lanamiz")
    elif data=="b2":
        if balance>1000:
            balance-=1000
            await call.message.answer("Sotib olindi\nTez orada siz bila bo'g'lanamiz")
        else:
            await call.message.answer("Coin yetarli emas?")
    elif data=="b3":
        if balance>3000:
            balance-=3000
            await call.message.answer("Sotib olindi\nTez orada siz bila bo'g'lanamiz")
        else:
            await call.message.answer("Coin yetarli emas?")
    elif data=="b4":
        if balance>3200:
            balance-=3200
            await call.message.answer("Sotib olindi\nTez orada siz bila bo'g'lanamiz")
        else:
            await call.message.answer("Coin yetarli emas?")
    elif data=="b5":
        if balance>3500:
            balance-=3500
            await call.message.answer("Sotib olindi\nTez orada siz bila bo'g'lanamiz")
        else:
            await call.message.answer("Coin yetarli emas?")
    elif data=="b6":
        if balance>1000:
            balance-=1000
            await call.message.answer("Sotib olindi\nTez orada siz bila bo'g'lanamiz")
        else:
            await call.message.answer("Coin yetarli emas?")
    else:
        await call.message.answer("qaytarildi",reply_markup=menu_button)
    await call.answer()

@dp.callback_query(F.data=='back')
async def handler(call:CallbackQuery):
    await call.message.answer("Orqaga qaytarildi",reply_markup=menu_button)
    await call.answer()
    
   
async def main():
    print('Bot is start...')
    await dp.start_polling(bot)

if __name__=='__main__':
    asyncio.run(main())