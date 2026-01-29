import discord
from discord.ext import commands
import json
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

ARQUIVO = "pontos.json"

def carregar_pontos():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    return {}

def salvar_pontos(dados):
    with open(ARQUIVO, "w") as f:
        json.dump(dados, f, indent=4)

@bot.event
async def on_ready():
    print(f"Bot ligado como {bot.user}")

@bot.command()
@commands.has_permissions(administrator=True)
async def addpontos(ctx, membro: discord.Member, quantidade: int):
    pontos = carregar_pontos()
    user_id = str(membro.id)

    pontos[user_id] = pontos.get(user_id, 0) + quantidade
    salvar_pontos(pontos)

    await ctx.send(f"✅ {quantidade} pontos adicionados para {membro.mention}")

@bot.command()
async def pontos(ctx, membro: discord.Member = None):
    pontos = carregar_pontos()
    membro = membro or ctx.author
    user_id = str(membro.id)

    total = pontos.get(user_id, 0)
    await ctx.send(f"⭐ {membro.mention} tem **{total} pontos**")

import os
bot.run(os.getenv("DISCORD_TOKEN"))

