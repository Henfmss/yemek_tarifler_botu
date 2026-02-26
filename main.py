import discord
from discord.ext import commands
import sqlite3
from config import token
DATABASE = "yemekler.db"


intents = discord.Intents.default()
intents.messages = True
intents.message_content = True

# Komut önekini tanımlama
bot = commands.Bot(command_prefix='!', intents=intents)

# Bot hazır olduğunda tetiklenen bir olay
@bot.event
async def on_ready():
    print(f'{bot.user.name} botu çalışmaya hazır!')

# Yeni bir üye katıldığında tetiklenen bir olay
@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name='ortak')
    if channel:
        await channel.send(f'Sunucuya hoş geldin, {member.mention}!')

# !ping komutuna basit bir yanıt
@bot.command()
async def ping(ctx):
    await ctx.send('Pong!')

# Kullanıcıyı adıyla selamlayan !hello komutu
@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba, {ctx.author.mention}!')

# Kullanıcının mesajını tekrarlayan !echo komutu
@bot.command()
async def echo(ctx, *, message: str):
    await ctx.send(message)

# Komut hata işleme
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send('Lütfen gerekli tüm argümanları sağlayın')
    elif isinstance(error, commands.CommandNotFound):
        await ctx.send('Komut bulunamadı!')
    else:
        await ctx.send('Komut çalıştırılırken bir hata oluştu.')
@bot.command()
async def tarif(ctx,*,yemek:str):
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    cur.execute("SELECT tarif, malzemeler FROM yemekler WHERE yemek LIKE ?",({yemek},))
    result = cur.fetchall()
    conn.close()
    tarif,malzeme = result
    await ctx.send(f"İşte tarif = {tarif}, ve Malzemeler: {malzeme}")
    


bot.run(token)