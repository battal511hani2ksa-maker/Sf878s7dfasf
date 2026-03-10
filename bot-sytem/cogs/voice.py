import discord
from discord.ext import commands

class Voice(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def join(self, ctx):
        """يدخل البوت في نفس الروم الصوتي الذي أنت فيه"""
        # تحقق أنك متصل بروم صوتي
        if not ctx.author.voice or not ctx.author.voice.channel:
            await ctx.send("❌ أنت غير متصل بأي روم صوتي حالياً.")
            return

        channel = ctx.author.voice.channel

        # إذا البوت متصل مسبقاً في روم
        if ctx.voice_client:
            try:
                await ctx.voice_client.move_to(channel)
                await ctx.send(f"✅ تم نقل البوت إلى الروم: {channel.name}")
            except Exception as e:
                await ctx.send(f"❌ حدث خطأ عند النقل: {e}")
        else:
            try:
                await channel.connect()
                await ctx.send(f"✅ دخلت الروم الصوتي: {channel.name}")
            except Exception as e:
                await ctx.send(f"❌ حدث خطأ عند الدخول: {e}")

    @commands.command()
    async def lev(self, ctx):
        """يجعل البوت يخرج من أي روم صوتي"""
        if ctx.voice_client:
            await ctx.voice_client.disconnect()
            await ctx.send("✅ خرجت من الروم الصوتي.")
        else:
            await ctx.send("❌ البوت غير متصل بأي روم صوتي.")

async def setup(bot):
    await bot.add_cog(Voice(bot))