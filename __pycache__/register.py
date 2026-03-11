from aiogram import Router, FSMContext, F
from aiogram.types import Message

from states.register import Register

router = Router()

@router.message(F.text == "Register")
async def register(msg=Message,state=FSMContext):   
    await msg.answer("Registratsiya jarayonini boshlaymiz. Ismingizni kiriting:")
    await state.set_state(Register.name)