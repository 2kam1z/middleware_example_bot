import logging

from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.types import (
    CallbackQuery,
    Message,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from filters.filters import MyTrueFilter, MyFalseFilter
from lexicon.lexicon import LEXICON_RU

logger = logging.getLogger(__name__)

user_router = Router()


@user_router.message(CommandStart(), MyTrueFilter())
async def process_start_command(message: Message):
    logger.debug("Вошли в хендлер, обрабатывающий команду /start")
    button = InlineKeyboardButton(text="Кнопка", callback_data="button_pressed")
    markup = InlineKeyboardMarkup(inline_keyboard=[[button]])
    await message.answer(text=LEXICON_RU["/start"], reply_markup=markup)
    logger.debug("Вышли из хендлера, обрабатывающего команду /start")


@user_router.callback_query(F.data, MyTrueFilter())
async def process_button_click(callback: CallbackQuery):
    logger.debug("Вошли в хендлер, обрабатывающий нажатие на инлайн кнопку")
    await callback.answer(text=LEXICON_RU["button_pressed"])
    logger.debug("Вышли из хендлера, обрабатывающкго нажатие на инлайн кнопку")

@user_router.message(F.text, MyFalseFilter())
async def process_text(message: Message):
    logger.debug("Вошли в хэндлер, обрабатывающий текст")
    logger.debug("Выходим из хэндлера, обрабатывающего текст")