import discord

MIDDLEMAN_ROLE_ID = 1475086251634856077
TICKET_CATEGORY_ID = 1471740703339188330

def create_embed(title, description):
    return discord.Embed(
        title=title,
        description=description,
        color=discord.Color.blurple()
    )

def is_middleman(ctx):
    return any(role.id == MIDDLEMAN_ROLE_ID for role in ctx.author.roles)