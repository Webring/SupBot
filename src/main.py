import asyncio
import json
import logging
import sys
from os import getenv

import httpx
from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

TOKEN = getenv("BOT_TOKEN")
PHONE_NUMBER = getenv("PHONE_NUMBER")
LAST_4_CARD_NUMBER = getenv("LAST_4_CARD_NUMBER")

dp = Dispatcher()


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Hello, {html.bold(message.from_user.full_name)}!")


@dp.message(Command("limits"))
async def balance_handler(message: Message) -> None:
    msg = await message.reply("Ищу инфу...")
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"https://meal.gift-cards.ru/api/1/virtual-cards/%2B{PHONE_NUMBER}/{LAST_4_CARD_NUMBER}/limits"
            )

        data = response.json()
        pretty_data = json.dumps(data, indent=4, ensure_ascii=False)

        await msg.edit_text(
            f"```\n{pretty_data}\n```",
            parse_mode=ParseMode.MARKDOWN
        )
    except httpx.ConnectError:
        await msg.edit_text("Произошла ошибка! Попробуйте позже!")


async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
