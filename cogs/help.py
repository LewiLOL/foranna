from discord.ext import commands
import discord

class Help(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def help(self, ctx):
        embed = discord.Embed(
            title="**HELP CENTER**",
            description=(
                "**Available Commands:**\n\n"
                "────────────────────────────\n"
                "**Panel**\n"
                "• `.panel` – Opens the Middleman request panel.\n\n"
                "**Fee**\n"
                "• `.fee` – Manage and select fees for trades.\n\n"
                "**Join to Earn**\n"
                "• `.joinedtoearn` – Join as a hitter and earn with middlemen.\n\n"
                "**Middleman Info**\n"
                "• `.mminfo` – Get information about middlemen and services.\n\n"
                "**Add**\n"
                "• `.add` – Add new participants or items.\n\n"
                "**Close**\n"
                "• `.close` – Close a ticket or an ongoing session.\n\n"
                "**Create Ticket**\n"
                "• `.creatticket` – Open a new trade ticket.\n"
                "────────────────────────────\n"
                "Use the commands above responsibly to ensure smooth trading and interactions."
            ),
            color=discord.Color.blurple()
        )
        embed.set_footer(text="Middleman Bot – Secure, Fast, Reliable")
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Help(bot))