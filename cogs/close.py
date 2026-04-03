from discord.ext import commands
import asyncio
from utils.helpers import create_embed, is_middleman

class Close(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def close(self, ctx):
        if not is_middleman(ctx):
            return

        embed = create_embed(
            "# TICKET CLOSING",
            "-# ticket is closing in 5 seconds......"
        )

        await ctx.send(embed=embed)

        await asyncio.sleep(5)
        await ctx.channel.delete()

async def setup(bot):
    await bot.add_cog(Close(bot))