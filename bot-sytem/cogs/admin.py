import discord
from discord.ext import commands
from discord import app_commands
import datetime
from views.panel import ControlView

class Admin(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    # أمر مسح الرسائل
    @commands.command()
    @commands.has_permissions(manage_messages=True)
    async def clear(self, ctx, amount: int):
        await ctx.channel.purge(limit=amount)
        embed = discord.Embed(description=f"تم حذف {amount} رسالة", color=0x2f3136)
        await ctx.send(embed=embed, delete_after=5)

    # أمر سلاش /menu لعرض المنيو
    @app_commands.command(name="menu", description="اظهار قائمة التحكم")
    async def menu(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="لوحة التحكم",
            description="اختر من القائمة",
            color=0x2f3136
        )
        await interaction.response.send_message(embed=embed, view=ControlView(), ephemeral=True)

    # أمر bannad: يرسل رسالة مع منشن للعضو
    @commands.command()
    @commands.has_permissions(ban_members=True)
    async def bannad(self, ctx, user_id: int):
        try:
            user = await self.bot.fetch_user(user_id)
            await ctx.send(f"✅ تم\n<@{user_id}>")
        except:
            await ctx.send("❌ حدث خطأ، تأكد من الرقم.")

    # أمر tim: يعطي تايم اوت ساعة للعضو
    @commands.command()
    @commands.has_permissions(moderate_members=True)
    async def tim(self, ctx, user_id: int):
        guild = ctx.guild
        member = guild.get_member(user_id)
        if member is None:
            await ctx.send("❌ العضو غير موجود بالسيرفر.")
            return

        duration = datetime.timedelta(hours=1)
        try:
            await member.timeout(duration, reason="تايم اوت من الادمن")
            await ctx.send(f"✅ تم\n<@{user_id}> تم إعطاؤه تايم اوت لمدة ساعة.")
        except Exception as e:
            await ctx.send(f"❌ حدث خطأ: {e}")

async def setup(bot):
    await bot.add_cog(Admin(bot))