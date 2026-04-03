from discord.ext import commands
import discord
from utils.helpers import is_middleman

class Fee(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def fee(self, ctx):
        if not is_middleman(ctx):
            return

        embed = discord.Embed(
            title="# FEE SELECTION",
            description=(
                "-# Choose one of the options below to select your fee:\n"
                "• **Pay Full** – Settle the full fee immediately.\n"
                "• **Split Fee** – Share the fee with the other trader.\n\n"
                "Select wisely!"
            ),
            color=discord.Color.blurple()
        )

        view = FeeView(ctx)
        await ctx.send(embed=embed, view=view)


class FeeView(discord.ui.View):
    def __init__(self, ctx):
        super().__init__(timeout=180)
        self.user1 = ctx.author  # Primary user for validation
        self.parent = ctx  # To keep reference to ctx if needed

    def is_valid_user(self, interaction):
        return interaction.user == self.user1

    @discord.ui.button(label="Pay Full", style=discord.ButtonStyle.green)
    async def full(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not self.is_valid_user(interaction):
            return await interaction.response.send_message(
                "🚫 You cannot interact with this ticket.", ephemeral=True
            )

        await interaction.response.send_message(
            f"# CONFIRMATION\n-# {interaction.user} have selected to pay full fee",
            view=ConfirmView(self, interaction.user, "full")
        )

    @discord.ui.button(label="Split Fee", style=discord.ButtonStyle.blurple)
    async def split(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not self.is_valid_user(interaction):
            return await interaction.response.send_message(
                "🚫 You cannot interact with this ticket.", ephemeral=True
            )

        await interaction.response.send_message(
            f"# CONFIRMATION\n-# {interaction.user} have selected split fee",
            view=ConfirmView(self, interaction.user, "split")
        )


class ConfirmView(discord.ui.View):
    def __init__(self, parent, chooser, fee_type):
        super().__init__(timeout=120)
        self.parent = parent
        self.chooser = chooser
        self.fee_type = fee_type

    def other_user(self):
        # In case of split fee, you might want a second user; keep logic simple
        return self.parent.user1 if self.chooser != self.parent.user1 else self.chooser

    @discord.ui.button(label="Confirm", style=discord.ButtonStyle.green)
    async def confirm(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user != self.other_user():
            return await interaction.response.send_message(
                "🚫 Only the relevant user can confirm.", ephemeral=True
            )

        await interaction.response.send_message(
            f"# FEE CONFIRMED\n-# Fee confirmed by {interaction.user}\n-# {self.chooser} chose **{self.fee_type}** fee",
            ephemeral=False
        )

    @discord.ui.button(label="Decline", style=discord.ButtonStyle.red)
    async def decline(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user != self.other_user():
            return await interaction.response.send_message(
                "🚫 Only the relevant user can decline.", ephemeral=True
            )

        await interaction.response.send_message(
            "# FEE DECLINED\n-# Selection declined. Choose again.", ephemeral=False
        )


async def setup(bot):
    await bot.add_cog(Fee(bot))