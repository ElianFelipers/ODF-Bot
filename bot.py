import discord
from discord.ext import commands
import yt_dlp

import os

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

@bot.event
async def on_ready():
    print(f"✅ Bot online como {bot.user}")

# ===== PING =====

@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong!")

# ===== BOAS-VINDAS =====

@bot.event
async def on_member_join(member):

    canal = discord.utils.get(
        member.guild.text_channels,
        name="geral"
    )

    if canal:

        await canal.send(
            f"👋 Bem-vindo {member.mention} ao servidor!"
        )

# ===== LIMPAR =====

@bot.command()
@commands.has_permissions(manage_messages=True)

async def limpar(ctx, quantidade: int):

    await ctx.channel.purge(
        limit=quantidade + 1
    )

    await ctx.send(
        f"🧹 {quantidade} mensagens apagadas.",
        delete_after=5
    )

# ===== RESPONDER MENÇÕES =====

@bot.event
async def on_message(message):

    if message.author == bot.user:
        return

    if bot.user in message.mentions:

        await message.channel.send(
            "🤖 Olá! Como posso ajudar?"
        )

    await bot.process_commands(message)

# ===== TOCAR MÚSICA =====

@bot.command()

async def p(ctx, *, musica):

    if not ctx.author.voice:

        await ctx.send(
            "❌ Entre em um canal de voz primeiro."
        )

        return

    canal = ctx.author.voice.channel

    if not ctx.voice_client:

        await canal.connect()

    vc = ctx.voice_client

    ydl_opts = {

        "format": "bestaudio/best",

        "noplaylist": True,

        "quiet": True

    }

    try:

        with yt_dlp.YoutubeDL(
            ydl_opts
        ) as ydl:

            if musica.startswith("http"):

                info = ydl.extract_info(
                    musica,
                    download=False
                )

            else:

                info = ydl.extract_info(
                    f"ytsearch:{musica}",
                    download=False
                )

                info = info["entries"][0]

            url = info["url"]

            titulo = info["title"]

        if vc.is_playing():

            vc.stop()

        vc.play(
            discord.FFmpegPCMAudio(url)
        )

        await ctx.send(
            f"🎵 Tocando: {titulo}"
        )

    except Exception as erro:

        await ctx.send(
            f"❌ Erro: {erro}"
        )

# ===== PAUSAR =====

@bot.command()

async def pausar(ctx):

    if ctx.voice_client:

        ctx.voice_client.pause()

        await ctx.send(
            "⏸️ Música pausada."
        )

# ===== CONTINUAR =====

@bot.command()

async def continuar(ctx):

    if ctx.voice_client:

        ctx.voice_client.resume()

        await ctx.send(
            "▶️ Música retomada."
        )

# ===== PULAR =====

@bot.command()

async def skip(ctx):

    if not ctx.voice_client:

        await ctx.send(
            "❌ Não estou em um canal de voz."
        )

        return

    if not ctx.voice_client.is_playing():

        await ctx.send(
            "❌ Nenhuma música está tocando."
        )

        return

    ctx.voice_client.stop()

    await ctx.send(
        "⏭️ Música pulada."
    )

# ===== PARAR =====

@bot.command()

async def stop(ctx):

    if ctx.voice_client:

        await ctx.voice_client.disconnect()

        await ctx.send(
            "⏹️ Música encerrada."
        )

bot.run(TOKEN)