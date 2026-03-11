from aiogram import Router,F
from aiogram.types import Message
from aiogram.filters import CommandStart,Command
from keyboards.reply import register,start_reply, start_reply_admin
from database.db import Database
from filters.adminfilter import RoleFilter


router = Router()

@router.message(CommandStart(),RoleFilter(role="admin"))
async def start_handler(msg:Message):
        await msg.answer("Assalomu alekum admin botga xush kelibsiz!!",reply_markup=start_reply_admin())

@router.message(CommandStart())
async def start_handler(msg:Message, db: Database):
    if await db.is_user_exists(msg.from_user.id):
        await msg.answer("Assalomu alekum botga xush kelibsiz!,\nSiz allaqachon ro'yxatdan o'tgansiz!",reply_markup=start_reply())
    else:
        await msg.answer("Assalomu alekum botga xush kelibsiz!,\nIltimos ro'yxatdan o'ting:",reply_markup=register())