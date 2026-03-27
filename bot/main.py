from aiogram import Bot,Dispatcher,F
from aiogram.filters import CommandStart,Command
from aiogram.types import Message
import asyncio

dp=Dispatcher()

@dp.message(CommandStart())
async def start_handler(msg:Message):
    await msg.answer("Assalomu Alaykum botga xush kelibsiz")

@dp.message(F.text=="Uzbekistan")
async def Davlat1_Wiki(msg:Message):
    await msg.answer("Toshkent Aholi soni: 37 mln")

@dp.message(F.text=="Hindiston")
async def Davlat2_Wiki(msg:Message):
    await msg.answer("Nyu-Dehli: 1,43 mlrd")

@dp.message(F.text=="Qozogiston")
async def Davlat_Wiki(msg: Message):
    await msg.answer("Astana Aholi soni: 20 mln")

@dp.message(F.text=="Rossiya")
async def Davlat_Wiki(msg: Message):
    await msg.answer("Moskva Aholi soni: 146 mln")

@dp.message(F.text=="AQSH")
async def Davlat_Wiki(msg: Message):
    await msg.answer("Washington Aholi soni: 333 mln")

@dp.message(F.text=="Xitoy")
async def Davlat1_Wiki(msg:Message):
    await msg.answer("Pekin Aholi soni: 1.41 mlrd")

@dp.message(F.text=="Turkiya")
async def Davlat2_Wiki(msg:Message):
    await msg.answer("Ankara: Aholi soni: 85 mln")

@dp.message(F.text=="Fransiya")
async def Davlat_Wiki(msg: Message):
    await msg.answer("Parij Aholi soni: 68 mln")

@dp.message(F.text=="Germaniya")
async def Davlat_Wiki(msg: Message):
    await msg.answer("Berlin Aholi soni: 84 mln")

@dp.message(F.text=="Yaponiya")
async def Davlat_Wiki(msg: Message):
    await msg.answer("Tokio Aholi soni: 125 mln")

async def main():
    bot=Bot(token="8628393530:AAEmRLHTFzLIbQvNsW4dH0xO-SuuTN9n9mk")
    
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())