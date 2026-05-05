import discord
import random
import requests

from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="$", intents=intents)

memes = [
    "memes/meme_1.jpeg",
    "memes/meme2.png",
    "memes/meme3.jpg"
]



@bot.event
async def on_ready():
    print(f"O bot foi conectado como {bot.user}")

@bot.command()
async def programming(ctx):
    chosen_memes= random.choice(memes)
    with open(chosen_memes, 'rb') as f:
        picture = discord.File(f)

    await ctx.send(file=picture)

def fox_image():
    urlfox = 'https://randomfox.ca/floof/'
    res = requests.get(urlfox)
    data = res.json()
    return data['image']
@bot.command()
async def fox(ctx):
    fox = fox_image()
    await ctx.send(fox)

def dog_image():
    urldog = 'https://random.dog/woof.json'
    res = requests.get(urldog)
    data = res.json()
    return data['url']
@bot.command()
async def dog(ctx):
    dog = dog_image()
    await ctx.send(dog)


bot.run("cole o token aq")