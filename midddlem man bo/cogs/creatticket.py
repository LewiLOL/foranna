from discord.ext import commands
import discord
from utils.helpers import is_middleman

class CreateTicket(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def creatticket(self, ctx):
        if not is_middleman(ctx):
            return

        guild = ctx.guild
        category = ctx.channel.category

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            ctx.author: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }

        channel = await guild.create_text_channel(
            name=f"ticket-{ctx.author.name}",
            category=category,
            overwrites=overwrites
        )

        await channel.send(f"{ctx.author.mention}")

        embed = discord.Embed(
            title="# Middle man request :400076cameraredlogo:",
            description=f"""
-# > First trader: {ctx.author}
-# > Second trader: Not set
-# > Middleman Not claimed

# Form :400076cameraredlogo: 

-# > One side of trade: Not set
-# > join private server? Not set
-# > ever used middleman before Not set
-# > additional notes: None

# Fees :400076cameraredlogo: 

-# > fees: Not selected
-# > users: Not selected
""",
            color=discord.Color.blurple()
        )

        await channel.send(embed=embed)

async def setup(bot):
    await bot.add_cog(CreateTicket(bot))