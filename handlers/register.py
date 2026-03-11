from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from database.db import Database
from states.register import Register
from database import db
from keyboards.reply import start_reply

router = Router()

@router.message(F.text == "Register")
async def register(msg=Message, state=FSMContext, db = Database()):   
    if await db.is_user_exists(msg.from_user.id):
        await msg.answer("Siz allaqachon ro'yxatdan o'tgansiz!",reply_markup=start_reply())
        await state.clear()
    else:
        await msg.answer("Registratsiya jarayonini boshlaymiz. Ismingizni kiriting:")
        await state.set_state(Register.name)

@router.message(Register.name)
async def register_name(msg=Message, state=FSMContext):
    await state.update_data(name=msg.text)
    await msg.answer("Familiyangizni kiriting:")
    await state.set_state(Register.surname)

@router.message(Register.surname)
async def register_surname(msg=Message, state=FSMContext):
    await state.update_data(surname=msg.text)
    await msg.answer("Yoshingizni kiriting:")
    await state.set_state(Register.age)

@router.message(Register.age)
async def register_age(msg=Message, state=FSMContext):

    await state.update_data(age=msg.text)
    await msg.answer("Telefon raqamingizni kiriting:")
    await state.set_state(Register.phone_number)

@router.message(Register.phone_number)
async def register_phone_number(msg=Message, state=FSMContext, db=Database()):
    await state.update_data(phone_number=msg.text)

    data = await state.get_data()
    await msg.answer(f"Ism: {data['name']}\nFamiliya: {data['surname']}\nYosh: {data['age']}\nTelefon raqami: {data['phone_number']}")
    await msg.answer("Ro'yxatdan o'tish muvaffaqiyatli yakunlandi!")
    await db.add_user(int(msg.from_user.id), data['name'], data['surname'], int(data['age']), data['phone_number'])
    await msg.answer("Ma'lumotlar bazaga saqlandi!", reply_markup=start_reply())
    await state.clear()