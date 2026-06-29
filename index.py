import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from aiogram.types import FSInputFile

TOKEN = "8797045900:AAEwOgv-F9pia4QtWhc2Ebm6B0BbVajjcM8"

dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(f"Salom, {html.bold(message.from_user.full_name)}! Mehmonxona botiga xush kelibsiz ")

@dp.message(Command("bron"))
async def bron_handler(message: Message):
    ser_img = FSInputFile("images/xona.jpg")
    await message.answer_photo(photo=ser_img, caption="Bron qilish uchun sana va xona turini yuboring")


@dp.message(Command("xona"))
async def xona_handler(message: Message):
    ser_img = FSInputFile("images/xona2.jpg")
    await message.answer_photo(photo=ser_img, caption="Bo'sh xonalar:\n1. Standart\n2. Lux\n3. VIP")

@dp.message(Command("narx"))
async def narx_handler(message: Message):
    ser_img = FSInputFile("images/xona3.jpg")
    await message.answer_photo(photo=ser_img, caption="Narxlar:\nStandart: 200k\nLux: 400k\nVIP: 700k")

@dp.message(Command("foto"))
async def foto_handler(message: Message):
    ser_img = "https://avatars.mds.yandex.net/get-altay/1775373/2a0000016ac6532979fd0af9e622d4971624/XXXL"
    await message.answer_photo(photo=ser_img, caption="Mehmonxona rasmlaridan biri")

@dp.message(Command("manzil"))
async def manzil_handler(message: Message):
    ser_img = FSInputFile("images/toshkent.jpg")
    await message.answer_photo(photo=ser_img, caption="Bizning manzil: Toshkent shahri")

@dp.message(Command("aloqa"))
async def aloqa_handler(message: Message):
    await message.answer("Bog'lanish uchun: https://t.me/Xusenov_Jahongir")

@dp.message(Command("yordam"))
async def yordam_handler(message: Message):
    await message.answer("Buyruqlar:\n""/bron\n""/xona\n""/narx\n""/foto\n""/manzil\n""/aloqa\n""/bekor\n""/mening_bronim\n""/wifi\n""/ovqat\n""/checkin")

@dp.message(Command("bekor"))
async def bekor_handler(message: Message):
    ser_img = FSInputFile("images/xona4.jpg")
    await message.answer_photo(photo=ser_img, caption="Broningiz bekor qilindi")


@dp.message(Command("mening_bronim"))
async def mening_bronim_handler(message: Message):
    ser_img = FSInputFile("images/xona6.jpg")
    await message.answer(photo=ser_img, caption="Sizda hozircha bron mavjud emas ")

@dp.message(Command("wifi"))
async def wifi_handler(message: Message):
    ser_img = FSInputFile("images/xona7.jpg")
    await message.answer_photo(
        photo=ser_img,
        caption="WiFi ma'lumotlari:\nLogin: hotel_guest\nParol: 12345678"
    )


@dp.message(Command("ovqat"))
async def ovqat_handler(message: Message):
    ser_img = FSInputFile("images/xona8.jpg")
    await message.answer_photo(
        photo=ser_img,
        caption="Ovqat vaqtlari:\nNonushta: 07:00 - 10:00\nTushlik: 12:00 - 15:00\nKechki ovqat: 18:00 - 22:00"
    )


@dp.message(Command("checkin"))
async def checkin_handler(message: Message):
    ser_img = FSInputFile("images/xona9.jpg")
    await message.answer_photo(
        photo=ser_img,
        caption="Check-in: 14:00\nCheck-out: 12:00"
    )

@dp.message()
async def echo_handler(message: Message):
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("Tushunmadim")

async def main():
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())












# import asyncio
# import logging
# import sys

# from aiogram import Bot, Dispatcher, html
# from aiogram.client.default import DefaultBotProperties
# from aiogram.enums import ParseMode
# from aiogram.filters import CommandStart, Command
# from aiogram.types import Message
# from aiogram.types import FSInputFile

# TOKEN = "8020267548:AAFto5BmkMuz71dCmrwR09dJc76HsK-TJk8"

# dp = Dispatcher()

# @dp.message(CommandStart())
# async def command_start_handler(message: Message):
#     await message.answer(f"Hello, {html.bold(message.from_user.full_name)}!")

# @dp.message(Command("service"))
# async def servic_info(message: Message):
#     image_url_file = FSInputFile("images/service.jpg")
#     await message.answer_photo(photo=image_url_file, caption="Siz service xizmatini tanladiz!")

# async def main():
#     bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
#     await dp.start_polling(bot)

# if __name__ == "__main__":
#     logging.basicConfig(level=logging.INFO, stream=sys.stdout)
#     asyncio.run(main())