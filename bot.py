import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.guilds = True
intents.messages = True
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

# القنوات والآيدي
TARGET_CHANNEL_ID = 1415482287700709436# القناة اللي دايمًا مقفولة
REACTION_CHANNEL_ID = 1414622016476287059# قناة الريأكشنات
COMMANDS_CHANNEL_ID = 1415507410000412744# قناة الأوامر
OWNER_USER_ID = 1278211309044895791# إنت (مالك البوت)

@bot.event
async def on_ready():
    print(f'✅ Bot is online as {bot.user.name}')

def is_owner_and_in_command_channel():
    async def predicate(ctx):
        return ctx.author.id == OWNER_USER_ID and ctx.channel.id == COMMANDS_CHANNEL_ID
    return commands.check(predicate)

@bot.command()
@is_owner_and_in_command_channel()
async def open(ctx):
    channel = bot.get_channel(TARGET_CHANNEL_ID)
    if channel:
        # القناة تفضل مقفولة (بس الاسم يتغير)
        await channel.edit(name='selling-stock🟢')
        everyone = ctx.guild.default_role
        await channel.set_permissions(everyone, send_messages=False)  # دايمًا مقفول
        await ctx.send("✅ Channel renamed to open but still locked.")
    else:
        await ctx.send("❌ Channel not found.")

@bot.command()
@is_owner_and_in_command_channel()
async def close(ctx):
    channel = bot.get_channel(TARGET_CHANNEL_ID)
    if channel:
        await channel.edit(name='selling-stock🔴')
        everyone = ctx.guild.default_role
        await channel.set_permissions(everyone, send_messages=False)  # مقفول برضه
        await ctx.send("🔒 Channel renamed to closed (locked).")
    else:
        await ctx.send("❌ Channel not found.")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.channel.id == REACTION_CHANNEL_ID:
        try:
            await message.add_reaction('🤍')
            await message.add_reaction('🔥')
        except Exception as e:
            print(f"❌ Failed to add reactions: {e}")

    await bot.process_commands(message)

@bot.event
async def on_guild_available(guild):
    channel = bot.get_channel(TARGET_CHANNEL_ID)
    if channel:
        everyone = guild.default_role
        await channel.set_permissions(everyone, send_messages=False)

# هنا بتحط التوكن من environment (مش مباشرة)
import os
bot.run(os.getenv("MTQxNTQ4NTEyNjU2OTM2NTUyNQ.G8j4w2.l2BjvSyNzrxR2UB4wlLfUvQwsUUhnsyiJm26BI"))
