import discord
from discord.ext import commands
import datetime
import config

class Protection(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    async def punish(self, guild, user, reason):

        member = guild.get_member(user.id)

        if not member:
            return

        bypass = discord.utils.get(member.roles, id=config.BYPASS_ROLE)
        if bypass:
            return

        duration = datetime.timedelta(minutes=config.TIMEOUT_DURATION)

        try:
            await member.timeout(duration, reason=reason)
        except:
            return

        log_channel = guild.get_channel(config.LOG_CHANNEL)

        embed = discord.Embed(
            title="🛡️ نظام الحماية",
            color=0xff0000
        )

        embed.add_field(name="المستخدم", value=f"{member} ({member.id})")
        embed.add_field(name="السبب", value=reason)
        embed.add_field(name="العقوبة", value="Timeout 1 ساعة")

        await log_channel.send(embed=embed)

    @commands.Cog.listener()
    async def on_guild_channel_delete(self, channel):

        async for entry in channel.guild.audit_logs(limit=1, action=discord.AuditLogAction.channel_delete):

            await self.punish(channel.guild, entry.user, "حذف روم")

    @commands.Cog.listener()
    async def on_guild_role_delete(self, role):

        async for entry in role.guild.audit_logs(limit=1, action=discord.AuditLogAction.role_delete):

            await self.punish(role.guild, entry.user, "حذف رول")

async def setup(bot):
    await bot.add_cog(Protection(bot))