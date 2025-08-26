import discord
from dotenv import dotenv_values
from discord.ext import commands
import sql
import argparse

env = dotenv_values(".env")

# Set up discord plot
#intents = discord.Intents(messages=True, message_content=True)
intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = discord.app_commands.CommandTree(client)



@tree.command(name = "register")
async def register(ctx: discord.Interaction):
    print("Register Command")
    if not sql.check_registered(ctx.user.id):
        sql.register_player(ctx.user.id)
        print(f"Registered Player {ctx.user.name} | {ctx.user.id}")
        await ctx.response.send_message("You've been registerd onto the game!", ephemeral=True)
    else:
        await ctx.response.send_message("You're already registered!", ephemeral=True)
    

    

guild = discord.Object(id=798206615349493780)
@client.event
async def on_ready():
    tree.copy_global_to(guild=guild)
    await tree.sync(guild =guild)
    print(f'We have logged in as {client.user}')
    

@client.event
async def on_message(message: discord.message):
    if message.author == client.user:
        return
    print(message.content)
if __name__ == '__main__':
    parser = argparse.ArgumentParser("Game-Bot")
    parser.add_argument('-c', '--clear', action='store_true', dest='clear')
    
    args = parser.parse_args()
    
    sql.setup_db(args.clear)
    
    client.run(env['DISCORD_BOT_TOKEN'])
