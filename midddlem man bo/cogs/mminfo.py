from discord.ext import commands
import discord

class MMInfo(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def mminfo(self, ctx):

        embed = discord.Embed(
            title="# MM INFO <a:47245redsiren:1471223542883287127>",
            description="""
-# > Seller gives the item to middleman
-# > buyer pay the seller
-# > middle man confirm and give items to buyer
-# > both trader vouch for middle man 

-# If anything happens outside ticket we are not responsible for that middleman/staff will never dm you
""",
            color=discord.Color.blurple()
        )

        view = discord.ui.View()

        b1 = discord.ui.Button(label="Understand", style=discord.ButtonStyle.green)
        b2 = discord.ui.Button(label="Have Question", style=discord.ButtonStyle.red)

        async def cb1(interaction):
            await interaction.response.send_message(f"{interaction.user} have understand the middleman process")

        async def cb2(interaction):
            await interaction.response.send_message(f"{interaction.user} have quation about middle man process")

        b1.callback = cb1
        b2.callback = cb2

        view.add_item(b1)
        view.add_item(b2)

        await ctx.send(embed=embed, view=view)

async def setup(bot):
    await bot.add_cog(MMInfo(bot))