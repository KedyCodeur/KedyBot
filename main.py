import discord
from discord.ext import commands 
from dotenv import load_dotenv
import os 
import asyncio
from discord import ui
from discord import ButtonStyle
import random
import math
from collections import deque
import yt_dlp
import json

# Load env vars (Railway secrets de destekler)
load_dotenv()

token = os.getenv("bot_token")
ytkey = os.getenv("ytkey")
FFMPEG_PATH = os.getenv("FFMPEG_PATH", "ffmpeg")  # Railway’de zaten yüklü

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="*", intents=intents, help_command=None)

languagePrev = "tr"
language = "tr"

playlist = deque()

@bot.event
async def on_ready():
    print("Bot aktif!")

# Kullanıcıya özel temp_file fonksiyonu
def get_temp_file(user_id):
    return f"song_temp_{user_id}.webm"

# Mesajlara cevap
@bot.event
async def on_message(message):
    if message.author.bot:
        return
    content = message.content.lower().strip()
    if content == "cevat":
        await message.channel.send("Büyük Adam" if language=="tr" else "Grave Gay!")
    elif content == "yanis":
        await message.channel.send("Arrête de pleurer wesh 😭")
    elif content == "indya":
        await message.channel.send("Le Racist Ultime 卐")
    elif content == "elie":
        await message.channel.send("Monsieur Le Noire")
    elif content == "ange":
        await message.channel.send("Le Prince De Benin")
    elif content == "houssam":
        await message.channel.send("Steve")
    elif content == "alp":
        await message.channel.send("Rosa Simp")
    elif content == "levi":
        await message.channel.send("Rüzgar")
    elif content == "alper":
        await message.channel.send("Eyfel Kucaklayan ! (opsiyonel)")
    elif content == "nilay":
        await message.channel.send("tehlikeli varlık")
    elif content == "cem":
        await message.channel.send("Otistiğim 🤓☝️" if language=="tr" else "L'Autiste Ultime 🤓☝️")
    elif content == "sarp":
        await message.channel.send("Romeo The Robot")
    elif content in ["oğuzhan", "ozzy"]:
        await message.channel.send("Gitar")
    await bot.process_commands(message)

# Komut hataları
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        msg = "Komut Tanınamadı!   Mevcut komutları görmek için *help" if language=="tr" else "Command inconnu. *help pour voir les commands existants"
        await ctx.channel.send(msg)
    elif isinstance(error, commands.MissingRequiredArgument):
        msg = "Zorunlu bir argüman eksik! Komutu `*help` ile kontrol et" if language=="tr" else "Il manque un argument obligatoire ! Vérifie la commande avec `*help`"
        await ctx.send(msg)

# Basit örnek: gay komutu
@bot.command()
async def gay(ctx):
    percent_gay = math.floor(random.random() * 100)
    if ctx.author.id == 1439892050320429056 or ctx.author.id == 751413429260124221:
        percent_gay = random.randint(80, 100)
    elif ctx.author.id == 507990281757655062:
        percent_gay = math.floor(random.random() * 10)
    gaymsg = "Senin gay olma ihtimalin" if language=="tr" else "T'es gay à quel pourcentage ?"
    await ctx.channel.send(f"{gaymsg} **%{percent_gay}** 🌈")

# Müzik ekleme
@bot.command()
async def add(ctx, *, song):
    if song not in playlist:
        playlist.append(song)
        await ctx.channel.send(f"Şarkınız Sıraya eklendi mevcut sıra {playlist.index(song)+1}" if language=="tr" else f"Votre chanson a été ajouté dans la file d'attente à l'index actuel {playlist.index(song)+1}")
    else:
        await ctx.send(f"Şarkı zaten sırada! Mevcut sıra: {playlist.index(song)+1}" if language=="tr" else f"La chanson est déjà dans la file ! Index actuel: {playlist.index(song)+1}")

# Müzik çalma
@bot.command()
async def music(ctx):
    if not ctx.author.voice:
        await ctx.send("Ses kanalında olmalısın!" if language=="tr" else "Tu dois étre dans un vocal!")
        return

    if playlist:
        link = playlist.popleft()
    else:
        await ctx.send("Playlist boş!" if language=="tr" else "Playlist est vide!")
        return

    channel = ctx.author.voice.channel
    vc = ctx.voice_client
    if not vc:
        vc = await channel.connect()

    temp_file = get_temp_file(ctx.author.id)

    ydl_opts = {
        "format": "bestaudio",
        "outtmpl": temp_file,
        "noplaylist": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(link, download=False)
        duration = info.get("duration")
        if duration > 1800:
            await ctx.channel.send("Video 30 dakikanın üzerinde !" if language=="tr" else "Le Vidéo dure plus de 30min!")
            return

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            ydl.download([link])
        except Exception:
            await ctx.send("Link geçersiz veya bir hata oluştu.")
            return

    def remove():
        if os.path.exists(temp_file):
            os.remove(temp_file)

    source = discord.FFmpegPCMAudio(temp_file, executable=FFMPEG_PATH)
    vc.play(source, after=remove)
    await ctx.send("Şarkı çalınıyor..." if language=="tr" else "la chanson a été mis...")

bot.run(token)
