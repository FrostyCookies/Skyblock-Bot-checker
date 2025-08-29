from discord.ext import commands
from utils.hypixel_api import fetch_skyblock_profile
from utils.scoring import calculate_bot_score

class SkyblockCheck(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="check")
    async def check(self, ctx, username: str):
        """Check if a Skyblock account looks botted."""
        data = fetch_skyblock_profile(username)
        if not data:
            await ctx.send(f"❌ Could not fetch profile for `{username}`")
            return

        score, reasons = calculate_bot_score(data)
        msg = f"🤖 **Bot Likelihood Score for {username}: {score}/100**\n"
        msg += "\n".join([f"- {r}" for r in reasons])
        await ctx.send(msg)

def setup(bot):
    bot.add_cog(SkyblockCheck(bot))
