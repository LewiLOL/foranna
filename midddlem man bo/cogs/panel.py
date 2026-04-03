from discord.ext import commands
import discord
from utils.helpers import is_middleman, MIDDLEMAN_ROLE_ID, TICKET_CATEGORY_ID

# ---------------- Panel Cog ----------------
class Panel(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def panel(self, ctx):
        if not is_middleman(ctx):
            return

        embed = discord.Embed(
            title="# ABOUT  MM SERVICE <a:D7_verified:1471223297067712745>",
            description="""# ABOUT  MM SERVICE <a:D7_verified:1471223297067712745>

**What we middle man **

<a:04_ksf_nf2u2:1471223324297134212>  STEAL A BRAINROT
<a:04_ksf_nf2u2:1471223324297134212> ADOPT ME
<a:04_ksf_nf2u2:1471223324297134212> GROW A GARDEN
<a:04_ksf_nf2u2:1471223324297134212> MM2
<a:04_ksf_nf2u2:1471223324297134212> Blox fruits

# WHAT IS A MIDDLE MAN <a:400076cameraredlogo:1471223074731986996> 

-# Basically, middle man is a server staff person who crops trade safe they hold item temporarily and release when both trader confirm 

# WHY SHOULD YOU USE MIDDLE MAN <a:400076cameraredlogo:1471225009140928814> 

-# Its protect you from scammer our their in trading community, ensure both side got thier item fairly and build trust in cross trade and community 

# IMPORTANT REMINDER <a:400076cameraredlogo:1471225009140928814> 

> • If anyone by name dm your it’s a scam it’s my one and only vortex mm server
> • Don’t trade any middle man outside the ticket if middle man do pls inform staff
> • Always listen to middle man but if anything happens and you got scammed report to staff

click request middle man button below to req for middle man 👇""",
            color=discord.Color.blurple()
        )

        view = discord.ui.View()
        button = discord.ui.Button(label="request mm", style=discord.ButtonStyle.green)

        async def callback(interaction: discord.Interaction):
            await interaction.response.send_message(
                "Select second trader:",
                view=UserSelectView(self.bot),
                ephemeral=True
            )

        button.callback = callback
        view.add_item(button)
        await ctx.send(embed=embed, view=view)


# ---------------- User Select ----------------
class UserSelect(discord.ui.UserSelect):
    def __init__(self, bot):
        super().__init__(placeholder="Select second trader", min_values=1, max_values=1)
        self.bot = bot

    async def callback(self, interaction: discord.Interaction):
        user2 = self.values[0]
        await interaction.response.send_modal(FormModal(self.bot, interaction.user, user2))


class UserSelectView(discord.ui.View):
    def __init__(self, bot):
        super().__init__(timeout=120)
        self.add_item(UserSelect(bot))


# ---------------- Form Modal ----------------
class FormModal(discord.ui.Modal, title="MM Request Form"):
    def __init__(self, bot, user1, user2):
        super().__init__()
        self.bot = bot
        self.user1 = user1
        self.user2 = user2

        self.trade = discord.ui.TextInput(label="what are you trader")
        self.private = discord.ui.TextInput(label="can you join private server link?")
        self.used = discord.ui.TextInput(label="did you ever used middle man before?")
        self.notes = discord.ui.TextInput(label="additional notes", required=False)

        self.add_item(self.trade)
        self.add_item(self.private)
        self.add_item(self.used)
        self.add_item(self.notes)

    async def on_submit(self, interaction: discord.Interaction):
        guild = interaction.guild

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            self.user1: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            self.user2: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.get_role(MIDDLEMAN_ROLE_ID): discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }

        channel = await guild.create_text_channel(
            name=f"ticket-{self.user1.name}",
            category=guild.get_channel(TICKET_CATEGORY_ID),
            overwrites=overwrites
        )

        await channel.send(f"{self.user1.mention} {self.user2.mention} <@&{MIDDLEMAN_ROLE_ID}>")

        embed = discord.Embed(
            title="# Middle man request :400076cameraredlogo:",
            description=f"""
-# > First trader: {self.user1}
-# > Second trader: {self.user2}
-# > Middleman Not claimed

# Form :400076cameraredlogo: 

-# > One side of trade: {self.trade.value}
-# > join private server? {self.private.value}
-# > ever used middleman before {self.used.value}
-# > additional notes: {self.notes.value}

# Fees :400076cameraredlogo: 

-# > fees: Not selected
-# > users: Not selected
""",
            color=discord.Color.blurple()
        )

        view = TicketButtons(self.user1, self.user2)
        await channel.send(embed=embed, view=view)
        await interaction.response.send_message("Ticket created", ephemeral=True)


# ---------------- Ticket Buttons ----------------
class TicketButtons(discord.ui.View):
    def __init__(self, user1, user2):
        super().__init__(timeout=None)
        self.user1 = user1
        self.user2 = user2
        self.claimed_by = None
        self.fee_type = "Not selected"
        self.fee_users = "Not selected"

    async def update_embed(self, interaction):
        embed = interaction.message.embeds[0]
        embed.description = f"""
-# > First trader: {self.user1}
-# > Second trader: {self.user2}
-# > Middleman {self.claimed_by if self.claimed_by else "Not claimed"}

# Fees :400076cameraredlogo: 

-# > fees: {self.fee_type}
-# > users: {self.fee_users}
"""
        await interaction.message.edit(embed=embed)

    @discord.ui.button(label="Claim", style=discord.ButtonStyle.green)
    async def claim(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not any(role.id == MIDDLEMAN_ROLE_ID for role in interaction.user.roles):
            return await interaction.response.send_message("Only middleman can claim", ephemeral=True)

        self.claimed_by = interaction.user
        await self.update_embed(interaction)
        await interaction.response.send_message(f"claimed by {interaction.user}")

    @discord.ui.button(label="Unclaim", style=discord.ButtonStyle.grey)
    async def unclaim(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.claimed_by = None
        await self.update_embed(interaction)
        await interaction.response.send_message(f"ticket has unclaimed by {interaction.user}")

    @discord.ui.button(label="Close", style=discord.ButtonStyle.red)
    async def close(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("ticket is closing in 5 seconds......")
        import asyncio
        await asyncio.sleep(5)
        await interaction.channel.delete()

    @discord.ui.button(label="Fee", style=discord.ButtonStyle.blurple)
    async def fee(self, interaction: discord.Interaction, button: discord.ui.Button):
        # Pass the actual users so FeeView can validate properly
        from cogs.fee import FeeView
        view = FeeView(user1=self.user1, user2=self.user2)
        await interaction.response.send_message(
            "# FEE SELECTION\n-# choose the buttons below",
            view=view
        )


# ---------------- Setup ----------------
async def setup(bot):
    await bot.add_cog(Panel(bot))