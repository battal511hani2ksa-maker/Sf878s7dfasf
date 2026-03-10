import discord
from discord.ext import commands
import asyncio
import config

intents = discord.Intents.all()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

# عند تشغيل البوت
@bot.event
async def on_ready():
    print(f"Bot is ready | {bot.user}")
    try:
        synced = await bot.tree.sync()  # مزامنة أوامر السلاش
        print(f"Synced {len(synced)} slash commands")
    except Exception as e:
        print(f"Failed to sync commands: {e}")

# تحميل جميع الـ Cogs
async def load_cogs():
    await bot.load_extension("cogs.protection")  # نظام الحماية
    await bot.load_extension("cogs.admin")       # أوامر الإدارة و AFK
    await bot.load_extension("cogs.voice")       # أوامر الرومات الصوتية

# تشغيل البوت
async def main():
    async with bot:
        await load_cogs()
        await bot.start(config.TOKEN)

asyncio.run(main())