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
import asyncio
import json


load_dotenv()
token = os.getenv("bot_token")
ytkey=os.getenv("ytkey")
FFMPEG_PATH = "C:\\ffmpeg\\bin\\ffmpeg.exe"  

intents=discord.Intents.default()
intents.message_content=True
intents.members=True
bot = commands.Bot(command_prefix="*",intents=intents,help_command=None)

languagePrev="tr"
language = "tr"







@bot.event
async def on_ready():
    print("okey aktif")

ezmsg="""Franchement, c’était tellement facile que je me demande si le mot « facile » a été inventé juste pour cette tâche. Sérieusement, j’ai commencé, j’ai regardé, et c’était fini avant même que je comprenne ce que je faisais. Même mon chat aurait pu le faire, et il passe son temps à dormir et à ignorer mes appels. Oui, même lui.

J’ai à peine eu besoin de réfléchir. Mes doigts tapaient presque tout seuls sur le clavier comme s’ils savaient ce que j’allais faire. C’était comme si l’univers avait dit : « Hé, aujourd’hui, tout est pour toi, prends ton temps… ou pas. » Même un café ne m’a pas réveillé, parce que je n’avais pas besoin d’énergie : le cerveau au repos, la tâche accomplie.

Et vous savez quoi ? J’avais le temps de faire une petite danse, juste pour célébrer, avant même que la première étape soit finie. La difficulté ? Elle n’a même pas frappé à ma porte. Si elle avait essayé, je l’aurais invitée à s’asseoir et lui offrir un petit chocolat chaud, parce que franchement, qui s’inquiète pour quelque chose d’aussi trivial ?

Chaque petit obstacle qui aurait pu exister était comme un moustique : insignifiant, agaçant seulement dans les films. Ici, rien. Absolument rien. Même regarder par la fenêtre et admirer les pigeons du quartier semblait plus compliqué que cette tâche. J’ai failli leur demander des conseils, mais je me suis dit : « Non, merci, je gère déjà tout avec brio. »

En résumé, c’était tellement simple que j’ai presque ri tout seul. Presque honteux de la facilité, mais trop content. Une promenade dans le parc, un croissant à la main, le soleil sur le visage, et voilà : tâche terminée. J’ai fait ça presque par ennui. Oui, par pur ennui."""

@bot.event
async def on_message(message):
    if message.content.lower().strip() == "cevat":
       if(language=="tr"):
            await message.channel.send("Büyük Adam")
       else:
            await message.channel.send("Grave Gay!")
    elif message.content.lower().strip()=="yanis":
        await message.channel.send("Arrête de pleurer wesh 😭")

    elif message.content.lower().strip()=="indya":
        await message.channel.send("Le Racist Ultime 卐")
    elif message.content.lower().strip()=="elie":
        await message.channel.send("Monsieur Le Noire")
    elif message.content.lower().strip()=="ange":
        await message.channel.send("Le Prince De Benin")
    elif message.content.lower().strip()=="houssam":
        await message.channel.send("Steve")
    elif message.content.lower().strip()=="alp":
        await message.channel.send("Rosa Simp")
    elif message.content.lower().strip()=="levi":
        await message.channel.send("Rüzgar")
    elif message.content.lower().strip()=="alper":
        await message.channel.send("Eyfel Kucaklayan ! (opsiyonel)")
    elif message.content.lower().strip()=="nilay":
        await message.channel.send("tehlikeli varlık")
    elif message.content.lower().strip()=="cem":
        cemmsg="Otistiğim 🤓☝️" if language=="tr" else "L'Autiste Ultime 🤓☝️"
        await message.channel.send(cemmsg)
    elif message.content.lower().strip()=="sarp":
        await message.channel.send("Romeo The Robot")
    elif message.content.lower().strip() in ["oğuzhan" , "ozzy"]:
        await message.channel.send("Gitar")
    elif message.content.lower().strip() =="ez" and message.author.id==507990281757655062:
        await message.channel.send(ezmsg)
    await bot.process_commands(message)



@bot.event
async def on_command_error(ctx,erreur):
    if isinstance(erreur,commands.CommandNotFound):
        msg = "Command inconnu.   *help pour voir les commands existants" if language =="fr" else "Komut Tanınamadı!   Mevcut komutları görmek için *help"
        await ctx.channel.send(msg)
    elif isinstance(erreur, commands.MissingRequiredArgument):
            msg = (
                "Il manque un argument obligatoire ! Vérifie la commande avec `*help`" 
                if language == "fr" 
                else "Zorunlu bir argüman eksik! Komutu `*help` ile kontrol et"
            )
            await ctx.send(msg)     



@bot.command()
async def lang(ctx,langue):
    global languagePrev
    global language
    if langue.lower().strip() == "tr":
        if languagePrev =="tr":
            await ctx.channel.send("Dil zaten Türkçe!")
            return
        language="tr"
        languagePrev="tr"
        await ctx.channel.send("Dil Türkçeye Ayarlandı.")

    elif langue.lower().strip() == "fr":
        if languagePrev =="fr":
            await ctx.channel.send("La langue est déjà le français")
            return
        language="fr"
        languagePrev="fr"
        await ctx.channel.send("La langue a changé en français")

    else:
        msg="Langue Inconnu !" if language=="fr" else "Geçersiz Dil ! "
        await ctx.channel.send(msg)


@bot.command()
async def duel(ctx,member: discord.Member):
    if language=="tr":
        await ctx.channel.send(f"{member.mention}, {ctx.author.mention} Seni kutsal bir düelloya davet ediyor.  Kabul ediyor musun ? (y/n)")
    else:
        await ctx.channel.send(f"{member.mention}, {ctx.author.mention} t'invite à un duel sacré. Acceptes-tu ? (y/n)")
   
    #Invitation
    async def accept():
        def person(m):
            if m.author==member and m.channel == ctx.channel:
                return True
        if language =="tr":
                try:
                    while True:
                        response= await bot.wait_for("message",check=person,timeout=10)
                        if response.content.lower().strip() not in ["y","n"]:
                            await ctx.channel.send("y/n")
                        else:
                            if response.content.lower().strip() == "y":

                                await ctx.channel.send("Düello kabul edildi.  Gazanız mübarek olsun!")
                                return True
                            else:
                                await ctx.channel.send("Düello reddedildi.  Görüyorumki aramızda bir korkak var...")
                                return False                                                
                            
                except:
                        await ctx.channel.send("10 saniyelik cevap  süresi doldu.")
                        return False
        else:
            try:
                while True:
                    response = await bot.wait_for("message", check=person, timeout=10)
                    if response.content.lower().strip() not in ["y", "n"]:
                        await ctx.channel.send("y/n")
                    else:
                        if response.content.lower().strip() == "y":
                            await ctx.channel.send("Duel accepté. Que ta bravoure soit bénie !")
                            return True
                        else:
                            await ctx.channel.send("Duel refusé. On dirait qu'il y a un lâche parmi nous...")
                            return False
            except:
                await ctx.channel.send("Le délai de 10 secondes pour répondre est écoulé.")
                return False
    duel_start = await accept()

    #Game
    class game(ui.View):
        def __init__(self, player):
            super().__init__(timeout=7) 
            self.player = player
            self.choice = None

        async def interaction_check(self, interaction: discord.Interaction) -> bool:
            if interaction.user != self.player:
                msg= "Bu butonlar sana ait değil!" if language =="tr" else "Ces boutons ne sont pas les tiens!"
                await interaction.response.send_message(msg, ephemeral=True)
                return False
            return True

        @discord.ui.button(label="🪨 Rock")
        async def rock_button(self, interaction: discord.Interaction, button):
            self.choice = "rock"
            msg = "Rock seçtin!" if language =="tr" else "T'as chosi le Rock"
            await interaction.response.send_message(msg, ephemeral=True)
            self.stop()

        @discord.ui.button(label="📄 Paper")
        async def paper_button(self, interaction: discord.Interaction, button):
            self.choice = "paper"
            msg = "Paper seçtin!" if language =="tr" else "T'as chosi le Paper"
            await interaction.response.send_message(msg, ephemeral=True)
            self.stop()

        @discord.ui.button(label="✂️ Scissors")
        async def scissors_button(self, interaction: discord.Interaction, button):
            self.choice = "scissors"
            msg = "Scissors seçtin!" if language =="tr" else "T'as chosi le Scissors"
            await interaction.response.send_message("Scissors seçtin!", ephemeral=True)
            self.stop()

    timeoutmsg="zaman aşımına uğradı." if language=="tr" else "a dépassé le délai."
    async def user1():
        view = game(ctx.author)
        msg = await ctx.channel.send(f"{ctx.author.mention} seçimini yapıyor...", view=view)
        await view.wait()
        if view.choice is None:
            await msg.edit(content=f"{ctx.author.mention} {timeoutmsg}", view=None)
        return view.choice

    async def user2():
        view = game(member)
        msg = await ctx.channel.send(f"{member.mention} seçimini yapıyor...", view=view)
        await view.wait()
        if view.choice is None:
            await msg.edit(content=f"{member.mention} {timeoutmsg}", view=None)
        return view.choice
   

    if duel_start==True:   
        msg="Kutsal düello başlıyor hamlenizi yapmak için 7 saniyeniz var!" if language =="tr" else "Le duel sacré commence ! Vous avez 7 secondes pour faire votre coup !"
        await ctx.channel.send(msg)
        winmsg = "Kutsal savaşın galibi oldu" if language == "tr" else "est le vainqueur de cette guerre sacrée !"
        egalmsg = "Aynı kudrete sahipsiniz" if language == "tr" else "Vous avez la même puissance"  
        user1_response, user2_response = await asyncio.gather(user1(), user2())
        nonewin="Cevap vermediği için hükmen mağlup edildi. Kazanan" if language=="tr"  else "Vainqueur par forfait – l'adversaire n'a pas répondu !"
        if user1_response==None and user2_response==None:
            noonemsg="7 saniye doldu ve kimse cevap vermedi." if language =="tr" else "7 secondes écoulées, personne n'a joué."

            await ctx.channel.send(noonemsg)
        elif user1_response==None and user2_response!=None:
            await ctx.channel.send(f"{nonewin} {member.mention} 🎉🎉🎉")
        elif user1_response!=None and user2_response==None:
            await ctx.channel.send(f"{nonewin} {ctx.author.mention} 🎉🎉🎉")
        else:
            move1=user1_response
            move2=user2_response
            await ctx.channel.send(f"{ctx.author.mention} -> {move1} VS  {member.mention} -> {move2}")
            if move1=="rock":
                if move2=="rock":
                    await ctx.channel.send(f"{ctx.author.mention} ve {member.mention} {egalmsg}.")
                elif move2=="paper":
                    await ctx.channel.send(f"{member.mention} {winmsg}")
                else:
                    await ctx.channel.send(f"{ctx.author.mention} {winmsg}")

            if move1=="paper":      
                if move2=="paper":
                    await ctx.channel.send(f"{ctx.author.mention} ve {member.mention} {egalmsg}.")
                elif move2=="scissors":
                    await ctx.channel.send(f"{member.mention} {winmsg}")
                else:
                    await ctx.channel.send(f"{ctx.author.mention} {winmsg}")

            if move1=="scissors":      
                if move2=="scissors":
                    await ctx.channel.send(f"{ctx.author.mention} ve {member.mention} {egalmsg}.")
                elif move2=="rock":
                    await ctx.channel.send(f"{member.mention} {winmsg}")
                else:
                    await ctx.channel.send(f"{ctx.author.mention} {winmsg}")


@bot.command()
async def gay(ctx):
    percent_gay=math.floor(random.random()*100)
    if ctx.author.id == 1439892050320429056 or ctx.author.id == 751413429260124221:
        percent_gay=random.randint(80,100)
    elif ctx.author.id==507990281757655062:
        percent_gay=math.floor(random.random()*10)
    
    gaymsg="Senin gay olma ihtimalin" if language=="tr" else "T'es gay à quel pourcentage ?"
    await ctx.channel.send(f"{gaymsg} **%{percent_gay}** 🌈")

@bot.command()
async def help(ctx):
    if language == "tr":
        help_text = (
            "**Bot Hakkında Kısa Bilgi**\n\n"
            "Bu bot sadece bu sunucuda çalışıyor. Başkası ekleyemez.\n\n"
            "**Komutlar:**\n"
            "• *gay → Gay olma yüzdesini gösterir\n"
            "• *wonder → Dünyanın 8.Harikası 'Benin Amazonu'\n"
            "• *duel @kişi → Kutsal düello başlatır\n"
            "• *snake → Efsanevi yılan oyununa başla\n"
            "• *lang tr / *lang fr → Dili değiştir\n"
            "• *add [şarkı_linki] → Şarkıyı kuyruğa ekler\n"
            "• *music → Kuyruktaki şarkıyı çalar\n"
            "• *stop → Çalan şarkıyı durdurur\n"
            "• *next → Sonraki şarkıyı çalar\n"
            "• *addfav [şarkı_linki] → Şarkıyı kendi favorilerine ekler\n"
            "• *favlist veya *favlist @kişi → Kendi veya belirtilen kişinin favori listesini gösterir\n"
            "• *favremove [sıra_numarası] → Favorilerden belirtilen sıradaki şarkıyı siler\n\n"
            "**Bazı kelimeler yazınca bot cevap veriyor:**\n"
            "İyi eğlenceler! 🎶🐍"
        )
    else:
        help_text = (
            "**Info sur le Bot**\n\n"
            "Ce bot fonctionne seulement sur ce serveur. Personne d'autre ne peut l'ajouter.\n\n"
            "**Commandes:**\n"
            "• *gay → Affiche le pourcentage gay\n"
            "• *wonder → La huitième merveille du monde 'Amazon Bénin'\n"
            "• *duel @quelqu'un → Commence un duel sacré\n"
            "• *snake → Jouer au célèbre jeu du serpent\n"
            "• *lang tr / *lang fr → Change la langue\n"
            "• *add [lien_chanson] → Ajoute une chanson à la file d'attente\n"
            "• *music → Joue la chanson dans la file\n"
            "• *stop → Arrête la chanson en cours\n"
            "• *next → Passe à la chanson suivante\n"
            "• *addfav [lien_chanson] → Ajoute la chanson à tes favoris personnels\n"
            "• *favlist ou *favlist @quelqu'un → Affiche tes favoris ou ceux de la personne mentionnée\n"
            "• *favremove [numéro] → Supprime la chanson à l'index indiqué de tes favoris\n\n"
            "**Certains mots font réagir le bot:**\n"
            "Amuse-toi bien! 🎶🐍"
        )

    await ctx.send(help_text)


class btn_snake(ui.View):
    def __init__(self, language):
        super().__init__()
        msg = "Oyunu Oyna" if language == "tr" else "Jouer"
        
        self.add_item(ui.Button(
            label=msg, 
            style=ButtonStyle.link, 
            url="https://kedycodeur.github.io/snakeGame/"
        ))

@bot.command()
async def snake(ctx):
    if language == "tr":
        _title = "🐍 Yılan Oyunu"
        msg_desc = "Yılan oyununu oynamak için başla! w, s, a ve d ile yönlendir. İyi Eğlenceler!"
    elif language == "fr":
        _title = "🐍 Jeu du Serpent"
        msg_desc = "Commence à jouer au jeu du serpent ! Dirige-le avec les touches w, s, a et d. Amuse-toi bien ! "
    
    oyun = discord.Embed(
        title=_title,
        description=msg_desc,
        color=discord.Color.green()
    )
    btn=btn_snake(language)
    await ctx.send(embed=oyun,view=btn)


@bot.command()
async def wonder(ctx):
    msg = """Le huiteme merveille du monde "L'Amazon Benin" """ if language =="fr" else "Dünyanın 8.harikası 'Benin Amazonu'"
    await ctx.channel.send(msg,file=discord.File("benin.jpg"))

playlist=deque()

@bot.command()
async def add(ctx,*,song):
    if song not in playlist:
        playlist.append(song)
        msg=f"Şarkınız Sıraya eklendi mevcut sıra {playlist.index(song)+1}" if language =="tr" else f"Votre chanson a été ajouté dans la file d'attente à l'index actuel {playlist.index(song)+1}"
        await ctx.channel.send(msg)
    else:
        await ctx.send(
        f"Şarkı zaten sırada! Mevcut sıra: {playlist.index(song)+1}" 
        if language=="tr" 
        else f"La chanson est déjà dans la file ! Index actuel: {playlist.index(song)+1}")
 
@bot.command()
async def stop(ctx):
    vc = ctx.voice_client 

    if not vc or not vc.is_connected():
        msg = "Bot şu an ses kanalında değil." if language=="tr" else "Le bot n'est pas dans un canal vocal."
        await ctx.send(msg)
        return

    if vc.is_playing():
        vc.stop()
        await asyncio.sleep(0.5)
        if os.path.exists(temp_file):
            os.remove(temp_file)
        msg = "Şarkı durduruldu!" if language=="tr" else "La chanson a été arrêtée !"
        await ctx.send(msg)
    else:
        msg = "Şu an çalan bir şarkı yok." if language=="tr" else "Aucune chanson n'est en train de jouer."
        await ctx.send(msg)

@bot.command()
async def next(ctx):
    vc = ctx.voice_client 

    if not vc or not vc.is_connected():
        msg = "Bot şu an ses kanalında değil." if language=="tr" else "Le bot n'est pas dans un canal vocal."
        await ctx.send(msg)
        return

    if not playlist:
        msg = "Kuyrukta çalacak şarkı yok." if language=="tr" else "Il n'y a pas de chanson dans la file d'attente."
        await ctx.send(msg)
        return

    vc.stop()
    await asyncio.sleep(0.5)
    if os.path.exists(temp_file):
        os.remove(temp_file)
    await music(ctx)




temp_file = "song_temp.webm"
@bot.command()

async def music(ctx):
    if not ctx.author.voice:
        await ctx.send("Ses kanalında olmalısın!") if language =="tr" else await ctx.send("Tu dois étre dans un vocal!")
        return

    if playlist:
        link=playlist.popleft()
    else:
        await ctx.send("Playlist boş!") if language =="tr" else await ctx.send("Playlist est vide!")
        return
    channel = ctx.author.voice.channel
    vc = ctx.voice_client

    if not vc:
        vc = await channel.connect()

    
    ydl_opts = {
        "format": "bestaudio",
        "outtmpl": temp_file,
        "noplaylist": True
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(link, download=False)
        duration = info.get("duration")
        if duration >1800:
            await ctx.channel.send("Video 30 dakikanın üzerinde !") if language =="tr" else  await ctx.channel.send("Le Vidéo dure plus de 30min!")
            return
       

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            ydl.download([link])
        except Exception as e:
            await ctx.send(f"Link is not good")
            return
    def remove():
        if os.path.exists(temp_file):
            os.remove(temp_file)

    source = discord.FFmpegPCMAudio(temp_file, executable=FFMPEG_PATH)
    vc.play(source,after=remove)

    await ctx.send(f"Şarkı çalınıyor...") if language =="tr" else await ctx.send(f"la chanson a été mis...")

    while vc.is_playing():
        await asyncio.sleep(1)
    




@bot.command()
async def addfav(ctx, url):
    user_id = str(ctx.author.id)


    try:
        with open("favories.json", "r", encoding="utf-8") as fhand:
            data = json.load(fhand)
    except FileNotFoundError:
        data = {}

    ydl_opts = {
        "format": "bestaudio",
        "outtmpl": temp_file,
        "noplaylist": True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            duration = info.get("duration")
            title = info.get("title") or "Bilinmeyen Şarkı"


            dangerous_chars = ['"', '\\', '/', '\b', '\f', '\n', '\r', '\t']
            for char in dangerous_chars:
                title = title.replace(char, "")

            if not duration or duration > 1800:
                msg = "Video 30 dakikanın üzerinde!" if language == "tr" else "Le vidéo dure plus de 30min!"
                await ctx.channel.send(msg)
                return


            if user_id not in data:
                data[user_id] = {"fav": {}}
            elif "fav" not in data[user_id]:
                data[user_id]["fav"] = {}


            if title in data[user_id]["fav"]:
                msg = "Bu şarkı zaten favorilerinde var!" if language == "tr" else "Cette chanson est déjà dans tes favoris!"
                await ctx.channel.send(msg)
                return


            data[user_id]["fav"][title] = url


            with open("favories.json", "w", encoding="utf-8") as fhand:
                json.dump(data, fhand, ensure_ascii=False, indent=4)

            msg = f"{title} favorilere eklendi!" if language == "tr" else f"{title} ajouté aux favoris!"
            await ctx.channel.send(msg)

    except Exception as e:
        await ctx.channel.send("Link geçersiz veya bir hata oluştu. Tekrar dene.")


@bot.command()
async def favlist(ctx,member: discord.Member):
    favs=""
    id = str(member.id) 
    with open("favories.json","r",encoding="utf-8") as fhand:
        data=json.load(fhand)
        if id not in data or not data[id]["fav"]:
            await ctx.channel.send("Favlist  boş") if language =="tr" else await ctx.channel.send("Votre liste des favoris est  vide")
            return
        for title,url in data[id]["fav"].items():
            favs += f"***{title}***  ->   <{url}> \n\n"
        msg = f"{member.mention} in favorileri\n\n\n{favs}" if language=="tr" else f"Les favoris de {member.mention}\n\n\n{favs} "
        await ctx.send(msg)

@bot.command()
async def favremove(ctx, index: int):
    with open("favories.json", "r", encoding="utf-8") as fhand:
        data = json.load(fhand)
        id = str(ctx.author.id)

        if id not in data or not data[id].get("fav"):
            await ctx.channel.send("Favlist boş" if language == "tr" else "Votre liste des favoris est vide")
            return

        fav_items = list(data[id]["fav"].items())  # dict -> list
        if index < 1 or index > len(fav_items):
            await ctx.channel.send("Geçersiz sıra numarası!" if language == "tr" else "Numéro invalide !")
            return

        title, url = fav_items[index - 1]  # tuple'ı ayır
        del data[id]["fav"][title]

    with open("favories.json", "w", encoding="utf-8") as fhand:
        json.dump(data, fhand, ensure_ascii=False, indent=4)

    await ctx.channel.send(f"{title} favorilerden silindi" if language == "tr" else f"{title} a été supprimé des favories")
bot.run(token)

#hey kedy 300KM ne kadar kolaydı

# kişiye özel fav ve insnalarda görevilir ister se direkt kendini etiketle aga 