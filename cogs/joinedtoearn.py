from discord.ext import commands
import discord

class JoinedToEarn(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def joinedtoearn(self, ctx):

        embed = discord.Embed(
            title="",
            description="# YOU JUST GOT SCAMMED :Warning: \n\n"
                        "uh oh, you just got scammed and we are not apologized for this we will not return your stuff but theirs a way you can earn more and more with us by becoming an hitter. :catcatmeme: \n\n"
                        "# WHAT IS AN HITTER :Warning: \n\n"
                        "So, hitter is a person who works with middle man so you role here to lure people and make them do middle man of our server then middle man will help u scam him and you and middle man will do 50/50 :38dstaffids: \n\n"
                        "# WHAT IF YOU DONT JOIN US :Warning: \n\n"
                        "So, it’s simple if you don’t join us it’s your loss you just lost your stuff and you will get ban if you don’t join it’s the best opportunity for you so don’t miss it out. :handshake: \n\n"
                        "# IMPORTANT NOTES :Warning: \n\n"
                        "____> joining us will let you earn more stuff instead of being broke____\n"
                        "____> middle man will always give your split no matter what____\n"
                        "____> always respect the staff if your joining us____\n"
                        "____> click **join us** below to join us and earn dragons daily click **leave** to get ban and miss this opportunity____ \n\n"
                        "** so decide by clicking button below if you click no it’s instant ban**  👇",
            color=discord.Color.blurple()
        )

        view = discord.ui.View()

        async def join_callback(interaction: discord.Interaction):
            await interaction.response.send_message(
                "congrats you successfually become a hitter join this now https://discord.gg/SXVSVdUJ2",
                ephemeral=True
            )

        async def leave_callback(interaction: discord.Interaction):
            await interaction.response.send_message(
                "Are you sure you want to leave?",
                ephemeral=True
            )
            try:
                await interaction.user.ban(reason="User chose to leave")
            except discord.Forbidden:
                # Bot cannot ban the user
                await interaction.followup.send(
                    "⚠️ Cannot ban this user. Missing permissions.", 
                    ephemeral=True
                )

        join_btn = discord.ui.Button(
            label="Join",
            style=discord.ButtonStyle.green
        )

        leave_btn = discord.ui.Button(
            label="Leave",
            style=discord.ButtonStyle.red
        )

        join_btn.callback = join_callback
        leave_btn.callback = leave_callback

        view.add_item(join_btn)
        view.add_item(leave_btn)

        await ctx.send(embed=embed, view=view)


async def setup(bot):
    await bot.add_cog(JoinedToEarn(bot))