from discord.ext import commands
import discord
from utils.helpers import create_embed, is_middleman

class Add(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def add(self, ctx, member: discord.Member):
        if not is_middleman(ctx):
            return

        await ctx.channel.set_permissions(member, read_messages=True, send_messages=True)

        embed = create_embed(
            "# USER ADDED",
            f"-# {member.mention} have added to the ticket you can continue now"
        )

        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Add(bot))