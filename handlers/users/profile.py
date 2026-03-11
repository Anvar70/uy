from aiogram import F, Router
from aiogram.types import Message
from database import db


router = Router()


@router.message(F.text == "Profile")
async def profile(msg:Message,db= db.Database()):
    tg_id=msg.from_user.id
    data = await db.profile(tg_id)    
    await msg.answer(f"Sizning ma'lumotlaringiz:\n Ismingiz: {data['name']}\n Familiyangiz: {data['surname']}\n Yoshingiz: {data['age']}\n Telefon raqamingiz: {data['phone_number']}\n Mansabingiz: {data['role']}")

