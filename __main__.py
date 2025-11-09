import discord
from discord.ext import commands
import yt_dlp
import asyncio

intents = discord.Intents.default() # Define los intentos
intents.message_content = True # Necesario para leer comentarios

# Configuracion para yt-dlp

YDL_OPTIONS = {
    'format': 'bestaudio',
    'noplaylist': True,
    'quiet': True,
}

FFMPEG_OPTIONS = {
    'options': "-vn"
}

#instancia del bot
bot = commands.Bot(command_prefix="z", intents = intents)

@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")


@bot.command()
async def hola(ctx):
    await ctx.send("hola crack como andas")

@bot.command()
async def sum(ctx, a, b):
    await ctx.send(f"{a+b}")

@bot.command(name = "join")
async def join(ctx):
    """Hace que el bot entre al canal de voz"""

    if(ctx.author.voice):
        channel = ctx.author.voice.channel
        await channel.connect()
        await ctx.send(f"🎧 Conectado al canal: **{channel}**")
    else:
        await ctx.send("connectate a un chat de voz mamawebo")

@bot.command(name="leave")
async def leave(ctx):
    """Desconecta al bot del canal de voz."""
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("👋 Desconectado del canal de voz.")
    else:
        await ctx.send("❌ No estoy conectado a ningún canal.")

@bot.command(name="play")
async def play(ctx, *, url: str):
    """Reproduce audio de un video de YouTube."""
    voice_client = ctx.voice_client

    if not voice_client:
        if ctx.author.voice:
            voice_client = await ctx.author.voice.channel.connect()
        else:
            await ctx.send("⚠️ Debes estar en un canal de voz.")
            return

    # Si ya está reproduciendo, detenerlo antes
    if voice_client.is_playing():
        voice_client.stop()

    await ctx.send(f"🎵 Reproduciendo: {url}")

    # Descargar o transmitir directamente el audio
    with yt_dlp.YoutubeDL(YDL_OPTIONS) as ydl:
        info = ydl.extract_info(url, download=False)
        audio_url = info['url']
        title = info.get('title', 'Desconocido')

    # Reproducir con FFmpeg
    source = await discord.FFmpegOpusAudio.from_probe(audio_url, **FFMPEG_OPTIONS)
    voice_client.play(source)
    await ctx.send(f"▶️ **{title}** está sonando.")


@bot.command(name="pause")
async def pause(ctx):
    """Pausa la reproducción actual."""
    voice_client = ctx.voice_client
    if voice_client and voice_client.is_playing():
        voice_client.pause()
        await ctx.send("⏸️ Música pausada.")
    else:
        await ctx.send("⚠️ No hay música reproduciéndose.")


@bot.command(name="playi")
async def resume(ctx):
    """Reanuda la reproducción pausada."""
    voice_client = ctx.voice_client
    if voice_client and voice_client.is_paused():
        voice_client.resume()
        await ctx.send("▶️ Reproducción reanudada.")
    else:
        await ctx.send("⚠️ No hay música pausada.")


@bot.command(name="stop")
async def stop(ctx):
    """Detiene la música."""
    voice_client = ctx.voice_client
    if voice_client and voice_client.is_playing():
        voice_client.stop()
        await ctx.send("⏹️ Reproducción detenida.")
    else:
        await ctx.send("⚠️ No hay nada que detener.")



bot.run("")