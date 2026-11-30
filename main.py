import discord
from discord.ext import commands
import sys
import traceback
import os
import discord
from discord.ext import commands
from aiohttp import ClientSession
from io import BytesIO
import qrcode
from discord.ui import View, Select, Modal, TextInput, Button
import asyncio
import sqlite3
import re
from discord import Interaction, Embed, File
from pymongo import MongoClient
import requests
import random
import time
import datetime
import json
import pytz
import datetime
from datetime import timedelta
import re 
import discord
from discord import app_commands
import json
import os
import datetime


intents = discord.Intents.all()
bot = commands.Bot(command_prefix='.', intents=intents, help_command=None)
Prefix = "."

intents.members = True

@bot.event
async def on_ready():

    print(f'We have logged in as {bot.user}')
    # In your main bot file (e.g., bot.py)

BOT_PREFIX = '.'

COMMAND_DATA = {
    "Economy": {
        "upi": {
            "aliases": ["gpay", "phonepe"],
            "usage": "`.upi <@user> <amount>`",
            "description": "Initiates a transfer of virtual currency to another user via a simulated UPI transaction.",
            "permissions": "None",
            "examples": [
                "`.upi @JohnDoe 500`",
                "`.upi @Alice 10.5`"
            ],
            "notes": "A small transaction fee might apply. Amount must be positive."
        },
                "setupi": {
            "aliases": ["setgpay", "setphonepe"],
            "usage": "`.setupi <enabled/disabled>`",
            "description": "Configures whether UPI transfers are enabled or disabled for the server's economy.",
            "permissions": "`Manage Server` or `Administrator`",
            "examples": [
                "`.setupi enabled`",
                "`.setupi disabled`"
            ],
            "notes": "Disabling prevents users from using corresponding transfer commands."
        },
        "ltc": {
            "aliases": ["litecoin"],
            "usage": "`.ltc <@user> <amount>`",
            "description": "Transfers a specified amount of LiteCoin (a secondary in-bot currency) to another user.",
            "permissions": "None",
            "examples": [
                "`.ltc @Bob 2.5`",
                "`.ltc @Eve 100`"
            ],
            "notes": "Ensure sufficient balance. May have different fees/limits."
        },
        # Add more Economy commands here (binance, paypal, mybal, max, etc.)
        "mybal": {
            "aliases": ["balance", "bal", "money"],
            "usage": "`.mybal`",
            "description": "Displays your current balance for all tracked currencies within the bot's economy.",
            "permissions": "None",
            "examples": ["`.mybal`"],
            "notes": "Provides a quick overview of your financial status."
        },
        "max": {
            "aliases": ["maxbet", "allin"],
            "usage": "`.max`",
            "description": "Automatically uses your maximum available balance for the next valid economy command that accepts numerical input.",
            "permissions": "None",
            "examples": ["`.bet .max`", "`.invest .max`"],
            "notes": "Typically a modifier, not a standalone action. Use with caution for high-risk activities."
            
        },
    },

    "Utility": {
        "ty": {
            "usage": "`.ty`",
            "description": "A simple command to express gratitude to another user. Can be integrated with a reputation system.",
            "permissions": "None",
            "examples": [
                "`.ty @JaneDoe`",
                "`.ty @BotMaster for the help!`"
            ],
            "notes": "Could potentially give a small amount of 'reputation' or 'karma'."
        },
        # Add more Utility commands here (, sreset, slb, reset, remove, pyn, mybal, max, lb, iv, i2c, c2i, fb, exchanged, delas, cv, add, ping, mc, av, userinfo, timer, si)
        "qr": {
            "usage": "`.qr <text_to_encode>`",
            "description": "Generates a QR code image from the provided text.",
            "permissions": "None",
            "examples": [
                "`.qr https://discord.com/invite/yourserver`",
                "`.qr Hello World!`"
            ],
            "notes": "Maximum text length may be limited."
        },
            "still": {
            "usage": "`.still <user>`",
            "description": "Asks someone they still want to continue the deal",
            "permissions": "None",
            "examples": [
                "`.still @dealer`",
            ],
            "notes": "Asks someone they want to still continue the deal"
        },
        "ping": {
            "usage": "`.ping`",
            "description": "Measures the bot's latency (response time) to the Discord API.",
            "permissions": "None",
            "examples": ["`.ping`"],
            "notes": "A lower ping indicates faster response times."
        },
        "add": {
            "aliases": ["give"],
            "usage": "`.add <@user> <amount>`",
            "description": "Adds deal ammount",
            "permissions": "`Administrator`",
            "examples": [
                "`.add @TargetUser paypal 500`",
                "`.add Diamond 5`"
            ],
            "notes": "Should be restricted to prevent abuse. Context-dependent usage."
        },
    },
    "Moderation": {
        "ban": {
            "usage": "`.ban <@user> [reason]`",
            "description": "Permanently removes a user from the server and prevents them from rejoining.",
            "permissions": "`Ban Members`",
            "examples": [
                "`.ban @ProblemUser Spamming`",
                "`.ban @RaidBot`"
            ],
            "notes": "Bot must have higher permissions than the target. Bans are logged."
        },
                 "lock": {
            "usage": "`.lock <command_name>`",
            "description": "Prevents a specific command from being used by anyone in the server, except for users with administrator permissions.",
            "permissions": "`Manage Channels` or `Administrator`",
            "examples": ["`.lock upi`", "`.lock gamble`"],
            "notes": "This is a global lock for the server. Admins can still bypass."
        },
        "unlock": {
            "usage": "`.unlock <command_name>`",
            "description": "Re-enables a specific command that was previously locked.",
            "permissions": "`Manage Channels` or `Administrator`",
            "examples": ["`.unlock upi`", "`.unlock gamble`"],
            "notes": "Only affects commands explicitly locked using `.lock`."
        },
        "lockall": {
            "usage": "`.lockall`",
            "description": "Locks down *all* non-administrative commands in the server.",
            "permissions": "`Administrator`",
            "examples": ["`.lockall`"],
            "notes": "A drastic measure, typically for maintenance or emergencies. Only Admin commands remain usable."
        },
        "unlockall": {
            "usage": "`.unlockall`",
            "description": "Re-enables all commands that were previously locked by `.lockall`.",
            "permissions": "`Administrator`",
            "examples": ["`.unlockall`"],
            "notes": "Use this to resume normal operations after a `lockall` state."
        },
        "kick": {
            "usage": "`.kick <@user> [reason]`",
            "description": "Removes a user from the server. Kicked users can rejoin with a new invite.",
            "permissions": "`Kick Members`",
            "examples": [
                "`.kick @TemporaryUser Not following rules`",
                "`.kick @Guest`"
            ],
            "notes": "Bot must have higher permissions than the target. Kicks are logged."
        },
        "mute": {
            "usage": "`.mute <@user> [duration] [reason]`",
            "description": "Prevents a user from speaking, typing, or reacting in any channel for a specified duration.",
            "permissions": "`Mute Members`",
            "examples": [
                "`.mute @LoudUser 5m Excessive shouting`",
                "`.mute @Troll Spreading misinformation`"
            ],
            "notes": "Requires a 'Muted' role setup. Duration can be 's', 'm', 'h', 'd'."
        },
        "purge": {
            "usage": "`.purge <amount>` OR `.purge <@user> <amount>`",
            "description": "Deletes a specified number of messages from the current channel. Can target messages from a specific user.",
            "permissions": "`Manage Messages`",
            "examples": [
                "`.purge 50`",
                "`.purge @Spammer 20`"
            ],
            "notes": "Discord API limits to messages within 14 days. Use with caution."
        },
        "nuke": {
            "usage": "`.nuke`",
            "description": "Deletes the current channel and then immediately recreates it with the exact same name, topic, and permissions.",
            "permissions": "`Manage Channels`",
            "examples": ["`.nuke`"],
            "notes": "**Extremely destructive.** All messages will be permanently lost. Use with extreme caution."
        },
        "addrole": {
            "usage": "`.addrole <@user> <role_name_or_id>`",
            "description": "Assigns a specified role to a mentioned user.",
            "permissions": "`Manage Roles`",
            "examples": [
                "`.addrole @NewMember Member`",
                "`.addrole @SpecialUser 123456789012345678`"
            ],
            "notes": "Bot's role must be above the role it's assigning. Role name is case-sensitive."
        },
        "removerole": {
            "usage": "`.removerole <@user> <role_name_or_id>`",
            "description": "Removes a specified role from a mentioned user.",
            "permissions": "`Manage Roles`",
            "examples": [
                "`.removerole @OldMember Visitor`",
                "`.removerole @TroubleMaker 987654321098765432`"
            ],
            "notes": "Bot's role must be above the role it's removing."
        },
    },
    # Add more categories as needed
}

prefix = '.'

class ConsolidatedHelpCommand(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

@bot.command()
async def help(ctx):
        embed = discord.Embed(
            title="📚 Bot Commands & Usage",
            description="Here's a list of all my commands, organized by category.",
            color=discord.Color.green()
        )

        # --- Utility Commands ---
        utility_commands = (
            "`ty`, `still`, `sreset`, `slb`, `reset`, `remove`, `qr`, `pyn`, `mybal`, `max`, "
            "`lb`, `iv`, `i2c`, `c2i`, `fb`, `exchanged`, `delas`, `cv`, `add`, "
            "`ping`, `mc`, `av`, `userinfo`, `timer`, `si`, `purge`, `nuke`, `client <@user>`, `calc`"
        )
        embed.add_field(name="📊 Utility Commands", value=utility_commands, inline=False) # inline=False makes it take full width

        # --- Moderation Commands ---
        moderation_commands = (
            "`lock`, `unlock`, `lockall`, `unlockall`, `addrole`, `removerole`, `ban`, `kick`, `mute`"
        )
        embed.add_field(name="🔨 Moderation Commands", value=moderation_commands, inline=False)

        # --- Economy Commands ---
        economy_commands = (
            "`upi`, `ltc`, `binance`, `paypal`, `setupi`, `setbinance`, `setpaypal`, `setltc`"
        )
        embed.add_field(name="💰 Economy Commands", value=economy_commands, inline=False)

        embed.set_footer(
            text=f"Requested by {ctx.author.display_name} | Prefix: {prefix}",
            icon_url=ctx.author.avatar.url
        )
         

        await ctx.send(embed=embed)


GUILD_ID = 1363464769067286639
# Replace 'CLIENT_ROLE_ID' with the ID of the role you want to assign
CLIENT_ROLE_ID = 1363464769121550431


@bot.command(name='client', help='Adds the "Client" role to a specified user.')
@commands.has_permissions(manage_roles=True) # Ensures only users with 'manage_roles' can use this command
async def add_client_role(ctx, member: discord.Member):
    """
    Adds the 'Client' role to the specified member.
    Usage: .client <@user>
    """
    guild = bot.get_guild(GUILD_ID)
    if guild is None:
        await ctx.send("Error: Could not find the specified guild. Please check GUILD_ID.")
        return

    client_role = guild.get_role(CLIENT_ROLE_ID)
    if client_role is None:
        await ctx.send("Error: Could not find the 'Client' role. Please check CLIENT_ROLE_ID.")
        return

    if client_role in member.roles:
        await ctx.send(f"{member.display_name} already has the '{client_role.name}' role.")
        return

    try:
        await member.add_roles(client_role)
        await ctx.send(f"Successfully added the '{client_role.name}' role to {member.display_name}.")
    except discord.Forbidden:
        await ctx.send("I don't have permission to assign roles. Please check my role hierarchy.")
    except discord.HTTPException as e:
        await ctx.send(f"An error occurred while adding the role: {e}")

@add_client_role.error
async def add_client_role_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("Please specify a user to add the role to. Usage: `.client <@user>`")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("Could not find that member. Please mention a valid user (e.g., `@username`).")
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send("You don't have the necessary permissions to use this command.")
    else:
        await ctx.send(f"An unexpected error occurred: {error}")


DATABASE_FILE = 'vouch_data.db' # SQLite database file for storing vouches
LOG_CHANNEL_ID = 1382007535841579038 # Replace with the ID of the channel where vouches should be logged

# --- Database Functions ---
def init_db():
    """Initializes the SQLite database and creates the vouches table if it doesn't exist."""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vouches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            username TEXT,
            message TEXT,
            rating INTEGER,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_vouch(user_id, username, message, rating):
    """Adds a new vouch entry to the database."""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    timestamp = datetime.datetime.now().isoformat()
    cursor.execute('''
        INSERT INTO vouches (user_id, username, message, rating, timestamp)
        VALUES (?, ?, ?, ?, ?)
    ''', (user_id, username, message, rating, timestamp))
    conn.commit()
    conn.close()

def get_vouch_count():
    """Retrieves the total number of vouches from the database."""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM vouches')
    count = cursor.fetchone()[0]
    conn.close()
    return count

# --- Bot Events ---
@bot.event
async def on_ready():
    """Event that runs when the bot successfully connects to Discord."""
    print(f'Logged in as {bot.user}!')
    init_db() # Initialize the database when the bot starts
    try:
        # Sync slash commands with Discord
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
        print(f"Error syncing commands: {e}")

# --- Slash Commands ---

@bot.tree.command(name="vouch", description="Submit a general vouch message with a rating.")
@app_commands.describe(
    message="Your vouch message.",
    rating="Rate from 1 (bad) to 5 (excellent)."
)
@app_commands.checks.cooldown(1, 60, key=lambda i: i.user.id) # 1 vouch per minute per user
async def vouch_command(interaction: discord.Interaction, message: str, rating: app_commands.Range[int, 1, 5]):
    """
    Handles the /vouch slash command.
    Records the vouch and sends its details to a designated log channel.
    """
    await interaction.response.defer(ephemeral=True) # Defer the response; only the user sees "Bot is thinking..."

    # Add the vouch to the database
    add_vouch(interaction.user.id, interaction.user.display_name, message, rating)
    total_vouches = get_vouch_count()

    # Get the log channel and send the vouch details
    log_channel = bot.get_channel(LOG_CHANNEL_ID)
    if log_channel:
        embed = discord.Embed(
            title="✨ New Vouch Entry ✨",
            description=f"**Message:** {message}\n**Rating:** {':star:' * rating} ({rating}/5)",
            color=discord.Color.gold() # A nice color for the embed
        )
        embed.set_footer(text=f"Submitted by {interaction.user.display_name} ({interaction.user.id}) | Total Vouches: {total_vouches}")
        embed.timestamp = datetime.datetime.now() # Add a timestamp to the embed
        await log_channel.send(embed=embed)
    else:
        print(f"Warning: Log channel with ID {LOG_CHANNEL_ID} not found. Vouch was recorded but not logged to channel.")

    # Send a public confirmation to the channel where the command was used
    await interaction.followup.send(
        f"Thank you for your vouch! Your rating was {rating}/5.\n"
        f"Your message: \"{message}\"\n"
        f"There are now a total of **{total_vouches}** vouches recorded.",
        ephemeral=False # This confirmation message will be visible to everyone
    )

@vouch_command.error
async def vouch_command_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    """Handles errors for the /vouch command, such as cooldowns."""
    if isinstance(error, app_commands.CommandOnCooldown):
        await interaction.response.send(f"Hey there! You're on cooldown. Please try again in {int(error.retry_after)} seconds.", ephemeral=True)
    else:
        print(f"An unexpected error occurred with /vouch: {error}")
        await interaction.response.send(f"Oops! An unexpected error occurred. Please try again later.", ephemeral=True)


@bot.tree.command(name="vouch_count", description="Get the total number of vouches recorded.")
async def vouch_count_command(interaction: discord.Interaction):
    """
    Displays the current total number of vouches recorded from the database.
    """
    await interaction.response.defer(ephemeral=False) # Defer the response; visible to everyone
    total_vouches = get_vouch_count()
    await interaction.followup.send(
        f"There are currently **{total_vouches}** vouches recorded.",
        ephemeral=False
    )

# --- Run Bot ---



# 1. User Info Command
@bot.command(name="userinfo", aliases=["whois", "ui"])
async def userinfo(ctx: commands.Context, member: discord.Member = None):
    """
    Displays information about a user.
    Usage: .userinfo [@user]
    Example: .userinfo @JohnDoe
    """
    if member is None:
        member = ctx.author

    embed = discord.Embed(
        title=f"User Info: {member.display_name}",
        color=discord.Color.blue(),
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.add_field(name="ID", value=member.id, inline=False)
    embed.add_field(name="Username", value=member.name, inline=True)
    embed.add_field(name="Discriminator", value=member.discriminator, inline=True)
    embed.add_field(name="Bot?", value="Yes" if member.bot else "No", inline=True)
    embed.add_field(name="Created Account", value=discord.utils.format_dt(member.created_at, "F"), inline=False)
    embed.add_field(name="Joined Server", value=discord.utils.format_dt(member.joined_at, "F"), inline=False)

    # Get roles (excluding @everyone)
    roles = [role.mention for role in member.roles if role.name != "@everyone"]
    if roles:
        embed.add_field(name=f"Roles ({len(roles)})", value=" ".join(roles), inline=False)
    else:
        embed.add_field(name="Roles", value="No roles other than @everyone", inline=False)

    await ctx.send(embed=embed)

# 3. Timer Command
@bot.command(name="timer", aliases=["remindme", "remind"])
async def timer(ctx: commands.Context, duration: str, *, message: str = "Timer finished!"):
    """
    Sets a timer.
    Usage: .timer <duration> [message]
    Examples: .timer 30s To take a break, !timer 5m
    """
    # Parse duration
    total_seconds = 0
    try:
        if duration.lower().endswith('s'):
            total_seconds = int(duration[:-1])
        elif duration.lower().endswith('m'):
            total_seconds = int(duration[:-1]) * 60
        elif duration.lower().endswith('h'):
            total_seconds = int(duration[:-1]) * 3600
        elif duration.lower().endswith('d'):
            total_seconds = int(duration[:-1]) * 86400
        else:
            await ctx.send("Invalid duration format. Use s (seconds), m (minutes), h (hours), or d (days). E.g., `30s`, `5m`, `1h`.")
            return

        if total_seconds <= 0:
            await ctx.send("Duration must be a positive number.")
            return
        if total_seconds > 86400 * 7: # Max 7 days to prevent abuse
            await ctx.send("Timer duration cannot exceed 7 days.")
            return

    except ValueError:
        await ctx.send("Invalid duration format. Use a number followed by s, m, h, or d. E.g., `30s`, `5m`, `1h`.")
        return

    # Convert total_seconds back to a human-readable format for confirmation
    def format_duration(seconds):
        days = seconds // 86400
        seconds %= 86400
        hours = seconds // 3600
        seconds %= 3600
        minutes = seconds // 60
        seconds %= 60
        parts = []
        if days: parts.append(f"{days} day{'s' if days != 1 else ''}")
        if hours: parts.append(f"{hours} hour{'s' if hours != 1 else ''}")
        if minutes: parts.append(f"{minutes} minute{'s' if minutes != 1 else ''}")
        if seconds: parts.append(f"{seconds} second{'s' if seconds != 1 else ''}")
        return ", ".join(parts) if parts else "0 seconds"

    await ctx.send(f"Timer set for {format_duration(total_seconds)}. I will remind you: '{message}'")

    await asyncio.sleep(total_seconds)

    # Send reminder in the original channel
    await ctx.send(f"{ctx.author.mention}, your timer for {format_duration(total_seconds)} has finished! Message: **{message}**")

 # 4. Server Info Command
@bot.command(name="serverinfo", aliases=["si", "guildinfo"])
async def serverinfo(ctx: commands.Context):
    """
    Displays information about the current server.
    Usage: .serverinfo
    """
    guild = ctx.guild # The guild (server) where the command was used

    if guild is None:
        await ctx.send("This command can only be used inside a server.")
        return

    embed = discord.Embed(
        title=f"Server Info: {guild.name}",
        color=discord.Color.green(),
        timestamp=datetime.datetime.now(datetime.timezone.utc),
    )

    if guild.icon:
        embed.set_thumbnail(url=guild.icon.url)
    if guild.owner:
        embed.add_field(name="Owner", value=guild.owner.mention, inline=True)
    embed.add_field(name="ID", value=guild.id, inline=True)
    embed.add_field(name="Created At", value=discord.utils.format_dt(guild.created_at, "F"), inline=False)
    embed.add_field(name="Members", value=guild.member_count, inline=True)
    embed.add_field(name="Channels", value=f"{len(guild.text_channels)} Text | {len(guild.voice_channels)} Voice", inline=True)
    embed.add_field(name="Roles", value=len(guild.roles), inline=True)
    embed.add_field(name="Boost Level", value=guild.premium_tier, inline=True)
    embed.add_field(name="Boosts", value=guild.premium_subscription_count, inline=True)

    await ctx.send(embed=embed)


# 1. Ban Command
@bot.command(name="ban", aliases= ['fuck'], description="Bans a member from the server.")
@commands.has_permissions(ban_members=True) # Check if the command invoker has ban permissions
@commands.bot_has_permissions(ban_members=True) # Check if the bot has ban permissions
async def ban(ctx: commands.Context, member: discord.Member, *, reason: str = "No reason provided."):
    """
    Bans a member from the server.
    Usage: !ban <@member> [reason]
    Example: !ban @BadUser Repeated violations
    """
    if member == ctx.author:
        await ctx.send("❌ You cannot ban yourself!")
        return
    if member.top_role >= ctx.author.top_role and ctx.author != ctx.guild.owner:
        await ctx.send("❌ You cannot ban a member who has an equal or higher role than you.")
        return
    if member.top_role >= ctx.guild.me.top_role:
        await ctx.send("❌ I cannot ban a member who has an equal or higher role than me.")
        return

    try:
        await member.ban(reason=reason)
        embed = discord.Embed(
            title="✅ Member Banned",
            description=f"**{member.display_name}** has been banned.",
            color=discord.Color.red()
        )
        embed.add_field(name="Reason", value=reason, inline=False)
        embed.set_footer(text=f"Banned by {ctx.author.display_name}", icon_url=ctx.author.display_avatar.url)
        await ctx.send(embed=embed)
        # Optional: DM the banned user
        try:
            await member.send(f"You have been banned from **{ctx.guild.name}** for: {reason}")
        except discord.Forbidden:
            print(f"Could not DM banned user {member.display_name}.")
    except discord.Forbidden:
        await ctx.send("❌ I don't have the necessary permissions to ban this member.")
    except Exception as e:
        await ctx.send(f"An error occurred while trying to ban {member.display_name}: {e}")

# 2. Kick Command
@bot.command(name="kick", description="Kicks a member from the server.")
@commands.has_permissions(kick_members=True) # Check if the command invoker has kick permissions
@commands.bot_has_permissions(kick_members=True) # Check if the bot has kick permissions
async def kick(ctx: commands.Context, member: discord.Member, *, reason: str = "No reason provided."):
    """
    Kicks a member from the server.
    Usage: !kick <@member> [reason]
    Example: !kick @TroubleMaker Breaking rules
    """
    if member == ctx.author:
        await ctx.send("❌ You cannot kick yourself!")
        return
    if member.top_role >= ctx.author.top_role and ctx.author != ctx.guild.owner:
        await ctx.send("❌ You cannot kick a member who has an equal or higher role than you.")
        return
    if member.top_role >= ctx.guild.me.top_role:
        await ctx.send("❌ I cannot kick a member who has an equal or higher role than me.")
        return

    try:
        await member.kick(reason=reason)
        embed = discord.Embed(
            title="✅ Member Kicked",
            description=f"**{member.display_name}** has been kicked.",
            color=discord.Color.orange()
        )
        embed.add_field(name="Reason", value=reason, inline=False)
        embed.set_footer(text=f"Kicked by {ctx.author.display_name}", icon_url=ctx.author.display_avatar.url)
        await ctx.send(embed=embed)
        # Optional: DM the kicked user
        try:
            await member.send(f"You have been kicked from **{ctx.guild.name}** for: {reason}")
        except discord.Forbidden:
            print(f"Could not DM kicked user {member.display_name}.")
    except discord.Forbidden:
        await ctx.send("❌ I don't have the necessary permissions to kick this member.")
    except Exception as e:
        await ctx.send(f"An error occurred while trying to kick {member.display_name}: {e}")

# 4. Purge (Clear Messages) Command
@bot.command(name="purge", aliases=["clear", "prune"], description="Deletes a specified number of messages.")
@commands.has_permissions(manage_messages=True) # Check if the command invoker has manage messages permission
@commands.bot_has_permissions(manage_messages=True) # Check if the bot has manage messages permission
async def purge(ctx: commands.Context, amount: int):
    """
    Deletes a specified number of messages from the channel.
    Usage: !purge <amount>
    Example: !purge 50
    """
    if amount <= 0:
        await ctx.send("❌ Please provide a positive number of messages to delete.")
        return
    if amount > 100: # Discord API limit for bulk delete is 100 messages at a time
        await ctx.send("❌ I can only delete up to 100 messages at a time.")
        return

    try:
        # Delete the command message itself + the specified amount
        deleted_messages = await ctx.channel.purge(limit=amount + 1)
        # Send a temporary confirmation message
        msg = await ctx.send(f"✅ Deleted {len(deleted_messages) - 1} messages.", delete_after=5)
    except discord.Forbidden:
        await ctx.send("❌ I don't have the necessary permissions to delete messages.")
    except discord.HTTPException as e:
        if e.code == 50035: # Invalid Form Body / Messages older than 14 days
             await ctx.send("❌ Cannot delete messages older than 14 days with `purge`.")
        else:
            await ctx.send(f"An error occurred while trying to purge messages: {e}")
    except Exception as e:
        await ctx.send(f"An unexpected error occurred while purging messages: {e}")

@bot.command(name="nuke", description="Deletes and recreates the current text channel.")
@commands.has_permissions(manage_channels=True) # Requires Manage Channels permission
@commands.bot_has_permissions(manage_channels=True) # Bot also needs Manage Channels
async def nuke(ctx: commands.Context):
    """
    Deletes the current text channel and recreates it, effectively clearing all messages.
    Usage: !nuke
    """
    # Ensure it's a text channel

    if not has_any_role(ctx.author):

        await ctx.send("You don't have permission to use this command")

        return
    if not isinstance(ctx.channel, discord.TextChannel):
        await ctx.send("❌ This command can only be used in a text channel.")
        return
    await ctx.send("⚠️ **WARNING:** This will delete and recreate this channel, clearing all messages. React with ✅ to confirm within 20 seconds.")

    def check(reaction, user):
        return user == ctx.author and str(reaction.emoji) == '✅' and reaction.message.id == sent_msg.id

    try:
        sent_msg = await ctx.send("Confirm Nuke?")
        await sent_msg.add_reaction('✅')
        await bot.wait_for('reaction_add', timeout=20.0, check=check)
    except asyncio.TimeoutError:
        await ctx.send("Nuke cancelled. No confirmation received.")
        return
    except Exception as e:
        await ctx.send(f"An error occurred during confirmation: {e}")
        return

    # Store channel details before deletion
    position = ctx.channel.position
    category = ctx.channel.category
    overwrites = ctx.channel.overwrites
    channel_name = ctx.channel.name
    channel_topic = ctx.channel.topic
    channel_nsfw = ctx.channel.is_nsfw()
    channel_slowmode_delay = ctx.channel.slowmode_delay

    try:
        # Delete the channel
        await ctx.channel.delete(reason=f"Channel nuked by {ctx.author.display_name}")

        # Create a new channel with the same properties
        new_channel = await ctx.guild.create_text_channel(
            name=channel_name,
            category=category,
            position=position,
            overwrites=overwrites,
            topic=channel_topic,
            nsfw=channel_nsfw,
            slowmode_delay=channel_slowmode_delay,
            reason=f"Channel recreated after nuke by {ctx.author.display_name}"
        )
        # Send confirmation message in the new channel
        nuke_content = f"Nuked !"

        await new_channel.send(content=nuke_content)

    except discord.Forbidden:
        await ctx.send("❌ I don't have the necessary permissions to delete or create channels.")
    except Exception as e:
        print(f"An error occurred during nuke operation: {e}")
        await ctx.send(f"An unexpected error occurred during nuke operation: {e}")


@bot.command(name='unmute', aliases=['untimeout'])
@commands.has_permissions(moderate_members=True)
@commands.bot_has_permissions(moderate_members=True)
async def unmute_command(ctx, member: discord.Member, *, reason: str = "No reason provided."):
    """
    Removes the timeout from a member.
    Usage: !unmute @user
    """
    try:
        # Check if the member is actually timed out
        if not member.timed_out:
            return await ctx.send(f"{member.mention} is not currently timed out.")

        await member.timeout(None, reason=reason) # Pass None to remove timeout
        await ctx.send(f'Timeout removed for {member.mention}.')
        # Optional: Log the action to a specific channel (ensure YOUR_LOG_CHANNEL_ID is set)
        # log_channel_id = YOUR_LOG_CHANNEL_ID # Replace with your channel ID
        # log_channel = bot.get_channel(log_channel_id)
        # if log_channel:
        #     embed = discord.Embed(
        #         title="Member Unmuted",
        #         description=f"**Member:** {member.mention} ({member.id})\n"
        #                     f"**Unmuted By:** {ctx.author.mention} ({ctx.author.id})\n"
        #                     f"**Reason:** {reason}",
        #         color=discord.Color.green(),
        #         timestamp=discord.utils.utcnow()
        #     )
        #     embed.set_thumbnail(url=member.avatar.url if member.avatar else None)
        #     await log_channel.send(embed=embed)

    except discord.Forbidden:
        # This means the bot doesn't have permissions or role hierarchy issues
        await ctx.send("I don't have permissions to remove timeout for this member. My highest role might be too low, or I lack 'Moderate Members' permission.")
    except Exception as e:
        # Catch any other unexpected error and print it to console for debugging
        print(f"DEBUG: An unexpected error occurred during unmute for {member.id}: {e}")
        await ctx.send(f"An unexpected error occurred. Please try again later. (Error ID: {e})") # Added Error ID for more info


import discord
from discord.ext import commands
from datetime import timedelta
import re # For parsing time durations
import pytz # For timezone awareness if needed for logging/display


# --- START OF THE FIX ---
# Move this function definition HERE, BEFORE the mute_command
def parse_time_duration(duration_str: str) -> timedelta | None:
    """
    Parses a string like '10m', '2h', '3d' into a timedelta object.
    Returns None if the format is invalid.
    """
    if not duration_str:
        return None

    match = re.fullmatch(r'(\d+)([mhwd])', duration_str.lower())
    if not match:
        return None

    value = int(match.group(1))
    unit = match.group(2)

    if unit == 'm':
        return timedelta(minutes=value)
    elif unit == 'h':
        return timedelta(hours=value)
    elif unit == 'd':
        return timedelta(days=value)
    elif unit == 'w': # Not directly supported by timedelta days, but can be converted
        return timedelta(weeks=value)
    return None



@bot.command(
    name='mute',
    aliases=['shutup', 'silence', 'timeout', 'to'],
    help='Timeouts/mutes a member for a specified duration. Defaults to 10 minutes.'
)
@commands.has_permissions(moderate_members=True) # Check if the invoker has timeout permissions
@commands.bot_has_permissions(moderate_members=True) # Check if the bot has timeout permissions
async def mute_command(
    ctx: commands.Context,
    member: discord.Member,
    duration_str: str = "10m", # Default to 10 minutes
    *,
    reason: str = "No reason provided."
):
    """
    Timeouts a member.
    Usage:
    !mute @user                 - Mutes for 10 minutes
    !mute @user 30m             - Mutes for 30 minutes
    !mute @user 2h              - Mutes for 2 hours
    !mute @user 7d              - Mutes for 7 days
    !mute @user 1h Bad behavior - Mutes for 1 hour with a reason
    Aliases: !shutup, !silence, !timeout
    """
    if member == ctx.author:
        return await ctx.send("You cannot mute yourself!")
    if member == bot.user:
        return await ctx.send("I cannot mute myself!")
    if member.top_role >= ctx.author.top_role and ctx.author != ctx.guild.owner:
        return await ctx.send(f"You cannot mute {member.mention} as their top role is equal to or higher than yours.")
    if member.top_role >= ctx.guild.me.top_role:
        return await ctx.send(f"I cannot mute {member.mention} as their top role is equal to or higher than mine.")

    # Parse duration
    duration = parse_time_duration(duration_str)

    if duration is None:
        return await ctx.send(
            f"Invalid duration format. Please use numbers followed by 'm' (minutes), 'h' (hours), 'd' (days).\n"
            f"Example: `!mute @user 30m` or `!mute @user 2h`."
        )

    # Discord's timeout limit is 28 days (4 weeks)
    max_duration = timedelta(days=28)
    if duration > max_duration:
        return await ctx.send("Cannot mute for longer than 28 days.")

    try:
        await member.timeout(duration, reason=reason)
        await ctx.send(f'{member.mention} has been muted for {duration_str} for reason: `{reason}`.')

        # Optional: Log the action to a specific channel
        # Replace 'YOUR_LOG_CHANNEL_ID' with the actual ID of your log channel
        log_channel_id = 1381158146881618011 # Replace with your channel ID
        log_channel = bot.get_channel(log_channel_id)
        if log_channel:
            embed = discord.Embed(
                title="Member Muted (Timeout)",
                description=f"**Member:** {member.mention} ({member.id})\n"
                            f"**Muted By:** {ctx.author.mention} ({ctx.author.id})\n"
                            f"**Duration:** {duration_str}\n"
                            f"**Reason:** {reason}",
                color=discord.Color.red(),
                timestamp=discord.utils.utcnow() # Always use UTC for timestamps
            )
            embed.set_thumbnail(url=member.avatar.url if member.avatar else None)
            await log_channel.send(embed=embed)

    except discord.Forbidden:
        await ctx.send("I don't have sufficient permissions to mute this member. Ensure my highest role is above theirs and I have 'Moderate Members' permission.")
    except Exception as e:
        await ctx.send(f"An unexpected error occurred: {e}")

@mute_command.error
async def mute_error(ctx: commands.Context, error: commands.CommandError):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("You don't have permission to use this command (`Moderate Members` required).")
    elif isinstance(error, commands.BotMissingPermissions):
        await ctx.send("I don't have permission to mute members (`Moderate Members` required).")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"Missing arguments. Usage: `!mute <member> [duration] [reason]`\n"
                       f"Duration examples: `10m`, `2h`, `7d` (defaults to 10m).")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("Could not find that member. Please mention a valid member.")
    else:
        await ctx.send(f"An unknown error occurred: {error}")
        print(f"Unhandled mute command error: {error}") # For debugging

@bot.command(name="call", description="Calls a specific user publicly and privately.")
@commands.cooldown(1, 5, commands.BucketType.user) # 1 use per user every 5 seconds
@commands.bot_has_permissions(send_messages=True, embed_links=True) # Bot needs to send messages & embeds in the channel
async def call_user_public_and_private(ctx: commands.Context, target_user: discord.Member, *, message: str = "your being called !"):
    if not has_any_role(ctx.author):

        await ctx.send("You don't have permission to use this command")

        return

    """
    Calls (pings) a specific user publicly and privately.
    Usage: !call <@user> [message]
    Examples: !call @JohnDoe Are you online?, !call @Alice Check your DMs!
    """

    if target_user.bot:
        await ctx.send("❌ You cannot call a bot.")
        return
        
    # Basic check to prevent explicit @everyone/@here or role mentions in the message
    if "@everyone" in message.lower() or "@here" in message.lower() or "<@&" in message.lower():
        await ctx.send("❌ You cannot use `@everyone`, `@here`, or mention roles within the call message itself.")
        return

    # 1. Prepare the embed for the DM to the target user
    dm_target_embed = discord.Embed(
        title=f"📞 Incoming Call from {ctx.author.display_name}!",
        description=f"**Message:** {message}\n"
                    f"**From Server:** {ctx.guild.name}\n"
                    f"**From Channel:** {ctx.channel.mention}",
        color=discord.Color.blue()
    )
    dm_target_embed.set_footer(text=f"Sent by {bot.user.display_name}", icon_url=bot.user.display_avatar.url)
    dm_target_embed.timestamp = datetime.datetime.now(datetime.timezone.utc)

    # --- Attempt to DM the target user ---
    try:
        await target_user.send(embed=dm_target_embed)
    except discord.Forbidden:
        # If the bot cannot DM the user (e.g., DMs closed, bot blocked)
        await ctx.send(f"❌ I could not DM {target_user.display_name}. They might have DMs closed or have blocked me.")
        return # Stop execution here if DM fails
    except Exception as e:
        await ctx.send(f"An unexpected error occurred while trying to DM {target_user.display_name}: {e}")
        return # Stop execution here if DM fails

    # 2. Prepare the message for the public channel (includes mention for public ping)
    public_message_content = f"Call sent to {target_user.display_name}"

    # Send the public message (with mention)
    try:
        await ctx.send(content=public_message_content)
    except discord.Forbidden:
        await ctx.author.send(f"❌ Your call was sent to {target_user.display_name} via DM, but I couldn't send the public message in {ctx.channel.mention} (missing permissions?).")
        # Proceed with DM confirmation even if public message fails
    except Exception as e:
        await ctx.author.send(f"An error occurred while sending the public message: {e}")
        # Proceed with DM confirmation even if public message fails

class EmbedBuilderModal(discord.ui.Modal):
    """A modal to collect initial embed details."""
    def __init__(self, current_embed: discord.Embed):
        super().__init__(title="Edit Embed Details")
        self.current_embed = current_embed

        self.title_input = discord.ui.TextInput(
            label="Embed Title",
            placeholder="Enter the embed title (leave blank for no title)",
            max_length=256,
            required=False,
            default=current_embed.title if current_embed.title else ""
        )
        self.add_item(self.title_input)

        self.description_input = discord.ui.TextInput(
            label="Embed Description",
            style=discord.TextStyle.long,
            placeholder="Enter the embed description (supports markdown)",
            required=False,
            default=current_embed.description if current_embed.description else ""
        )
        self.add_item(self.description_input)

        self.color_input = discord.ui.TextInput(
            label="Embed Color (Hex Code e.g., #FF0000 or 0xFF0000)",
            placeholder="Enter a hex color code for the embed",
            max_length=9, # 0xRRGGBB
            required=False,
            default=f"0x{current_embed.color.value:X}" if current_embed.color else ""
        )
        self.add_item(self.color_input)

    async def on_submit(self, interaction: discord.Interaction):
        # Update the embed based on modal input
        new_embed = self.current_embed
        
        # --- FIX APPLIED HERE ---
        # Use discord.Embed.Empty directly
        new_embed.title = self.title_input.value if self.title_input.value else discord.Embed.Empty
        new_embed.description = self.description_input.value if self.description_input.value else discord.Embed.Empty
        # --- END FIX ---

        try:
            if self.color_input.value:
                color_value = self.color_input.value.replace("#", "0x")
                new_embed.color = int(color_value, 16)
            else:
                new_embed.color = discord.Color.default() # Reset to default if blank
        except ValueError:
            await interaction.response.send_message("Invalid color format. Please use a hex code (e.g., #FF0000 or 0xFF0000).", ephemeral=True)
            return

        await interaction.response.edit_message(embed=new_embed, view=self.view)


class EmbedEditorView(discord.ui.View):
    """
    A view that allows editing, sending, or canceling an embed.
    It presents buttons for user interaction.
    """
    def __init__(self, original_author: discord.Member, initial_embed: discord.Embed = None):
        super().__init__(timeout=300) # 5 minutes timeout
        self.original_author = original_author
        self.current_embed = initial_embed if initial_embed else discord.Embed(
            title="Your New Embed",
            description="Start editing this embed using the buttons below!",
            color=discord.Color.blue()
        )
        self.message = None
        self.sent = False

    async def on_timeout(self):
        if self.message and not self.sent:
            await self.message.edit(content="Embed creation timed out.", view=None, embed=None)

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user != self.original_author:
            await interaction.response.send_message("You are not the author of this embed creation process.", ephemeral=True)
            return False
        return True

    @discord.ui.button(label="Edit Details", style=discord.ButtonStyle.primary, emoji="✍️")
    async def edit_details(self, interaction: discord.Interaction, button: discord.ui.Button):
        modal = EmbedBuilderModal(self.current_embed)
        modal.view = self
        await interaction.response.send_modal(modal)

    @discord.ui.button(label="Add/Edit Field", style=discord.ButtonStyle.secondary, emoji="➕")
    async def add_edit_field(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(
            "Please type the field details in the format: `name | value | inline (true/false)`\n"
            "Example: `My Field | This is the content | true`\n"
            "To edit an existing field, use its exact name.",
            ephemeral=True
        )
        try:
            msg = await bot.wait_for(
                "message",
                check=lambda m: m.author == self.original_author and m.channel == interaction.channel,
                timeout=60.0
            )
            parts = [p.strip() for p in msg.content.split('|')]
            if len(parts) < 2:
                await interaction.followup.send("Invalid format. Please provide at least `name | value`.", ephemeral=True)
                return

            name = parts[0]
            value = parts[1]
            inline = True
            if len(parts) > 2:
                inline_str = parts[2].lower()
                inline = inline_str == 'true' or inline_str == 'yes'

            field_exists = False
            for i, field in enumerate(self.current_embed.fields):
                if field.name == name:
                    self.current_embed.set_field_at(i, name=name, value=value, inline=inline)
                    field_exists = True
                    break
            if not field_exists:
                self.current_embed.add_field(name=name, value=value, inline=inline)

            await msg.delete()
            await interaction.followup.send("Field added/edited successfully!", ephemeral=True)
            await self.message.edit(embed=self.current_embed)
        except asyncio.TimeoutError:
            await interaction.followup.send("You took too long to provide field details.", ephemeral=True)

    @discord.ui.button(label="Remove Field", style=discord.ButtonStyle.danger, emoji="➖")
    async def remove_field(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not self.current_embed.fields:
            await interaction.response.send_message("This embed has no fields to remove.", ephemeral=True)
            return

        field_names = "\n".join([f"- {f.name}" for f in self.current_embed.fields])
        await interaction.response.send_message(
            f"Enter the exact name of the field to remove:\n```\n{field_names}\n```",
            ephemeral=True
        )
        try:
            msg = await bot.wait_for(
                "message",
                check=lambda m: m.author == self.original_author and m.channel == interaction.channel,
                timeout=60.0
            )
            field_to_remove = msg.content.strip()
            field_found = False
            for i, field in enumerate(self.current_embed.fields):
                if field.name == field_to_remove:
                    self.current_embed.remove_field(i)
                    field_found = True
                    break
            
            await msg.delete()
            if field_found:
                await interaction.followup.send(f"Field '{field_to_remove}' removed.", ephemeral=True)
                await self.message.edit(embed=self.current_embed)
            else:
                await interaction.followup.send(f"Field '{field_to_remove}' not found.", ephemeral=True)

        except asyncio.TimeoutError:
            await interaction.followup.send("You took too long to specify the field to remove.", ephemeral=True)


    @discord.ui.button(label="Set Image/Thumbnail", style=discord.ButtonStyle.secondary, emoji="🖼️")
    async def set_image_thumbnail(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(
            "Reply with the image URL you want to set. "
            "Add `thumb:` before the URL for a thumbnail, otherwise it's an image.\n"
            "Example: `https://example.com/image.png` (for image)\n"
            "Example: `thumb:https://example.com/thumbnail.png` (for thumbnail)\n"
            "Type `clear_image` or `clear_thumb` to remove them.",
            ephemeral=True
        )
        try:
            msg = await bot.wait_for(
                "message",
                check=lambda m: m.author == self.original_author and m.channel == interaction.channel,
                timeout=60.0
            )
            url_input = msg.content.strip()

            # --- FIX APPLIED HERE ---
            if url_input.lower() == "clear_image":
                self.current_embed.set_image(url=discord.Embed.Empty)
                response_msg = "Image cleared."
            elif url_input.lower() == "clear_thumb":
                self.current_embed.set_thumbnail(url=discord.Embed.Empty)
                response_msg = "Thumbnail cleared."
            # --- END FIX ---
            elif url_input.lower().startswith("thumb:"):
                url = url_input[6:].strip()
                self.current_embed.set_thumbnail(url=url)
                response_msg = "Thumbnail set."
            else:
                self.current_embed.set_image(url=url_input)
                response_msg = "Image set."

            await msg.delete()
            await interaction.followup.send(response_msg, ephemeral=True)
            await self.message.edit(embed=self.current_embed)
        except asyncio.TimeoutError:
            await interaction.followup.send("You took too long to provide the URL.", ephemeral=True)
        except Exception as e:
            await interaction.followup.send(f"An error occurred: {e}", ephemeral=True)

    @discord.ui.button(label="Set Footer/Timestamp", style=discord.ButtonStyle.secondary, emoji="🦶")
    async def set_footer(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(
            "Reply with footer details. Format: `text | icon_url | timestamp (true/false)`\n"
            "Example: `My Footer | https://example.com/icon.png | true`\n"
            "To clear: `clear_footer`",
            ephemeral=True
        )
        try:
            msg = await bot.wait_for(
                "message",
                check=lambda m: m.author == self.original_author and m.channel == interaction.channel,
                timeout=60.0
            )
            footer_input = msg.content.strip()

            # --- FIX APPLIED HERE ---
            if footer_input.lower() == "clear_footer":
                self.current_embed.set_footer(text=discord.Embed.Empty, icon_url=discord.Embed.Empty)
                self.current_embed.timestamp = discord.Embed.Empty # Empty also works for timestamp
                response_msg = "Footer and timestamp cleared."
            # --- END FIX ---
            else:
                parts = [p.strip() for p in footer_input.split('|')]
                # Use discord.Embed.Empty for parts that might be empty or missing
                text = parts[0] if parts and parts[0] else discord.Embed.Empty
                icon_url = parts[1] if len(parts) > 1 and parts[1] else discord.Embed.Empty
                set_timestamp = False
                if len(parts) > 2:
                    timestamp_str = parts[2].lower()
                    set_timestamp = timestamp_str == 'true' or timestamp_str == 'yes'

                self.current_embed.set_footer(text=text, icon_url=icon_url)
                self.current_embed.timestamp = datetime.datetime.now(datetime.timezone.utc) if set_timestamp else discord.Embed.Empty # Ensure UTC for timestamp
                response_msg = "Footer and timestamp set."

            await msg.delete()
            await interaction.followup.send(response_msg, ephemeral=True)
            await self.message.edit(embed=self.current_embed)
        except asyncio.TimeoutError:
            await interaction.followup.send("You took too long to provide footer details.", ephemeral=True)
        except Exception as e:
            await interaction.followup.send(f"An error occurred: {e}", ephemeral=True)

    @discord.ui.button(label="Send Embed", style=discord.ButtonStyle.success, emoji="✅")
    async def send_embed(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.sent = True
        await interaction.response.edit_message(content="Embed sent!", view=None, embed=self.current_embed)

    @discord.ui.button(label="Cancel", style=discord.ButtonStyle.danger, emoji="❌")
    async def cancel_embed(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.sent = True
        await interaction.response.edit_message(content="Embed creation canceled.", view=None, embed=None)
        self.stop()


@bot.command(name='embed', help='Starts an interactive embed creation process.')
async def create_embed_command(ctx: commands.Context):
    await ctx.send("Starting embed creation... Please use the buttons below to customize your embed.", ephemeral=True)
    view = EmbedEditorView(original_author=ctx.author)
    preview_message = await ctx.send(embed=view.current_embed, view=view)
    view.message = preview_message
    await view.wait()




@bot.command(name = '.qr')
async def qr(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1367373215864983683/1367373242737623050/IMG_20250501_095529.jpg?ex=68467211&is=68452091&hm=b563322482fde1261c7651f40ffbb45096ecf9d3c16f6934bbf1bec99e50a651&")


def has_any_role(member: discord.Member) -> bool:
    """
    Checks if a member has any of the specified roles.

    Parameters:
    - member (discord.Member): The member to check roles for.

    Returns:
    - bool: True if the member has any of the roles, False otherwise.
    """
    role_ids = [1363464769193115655]  # Specified role IDs

    for role in member.roles:
        if role.id in role_ids:
            return True
    return False



@bot.command()
async def mc(ctx):
    Members = ctx.guild.member_count
    await ctx.send(f'The Server has {Members} Members')

@bot.command()
async def lock(ctx, channel: discord.TextChannel = None):
    if ctx.author.guild_permissions.manage_channels:
        channel = channel or ctx.channel
        overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
        overwrite.send_messages = False
        await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
        await ctx.send(f"{channel.mention} has been Locked.")
    else:
        await ctx.send("You do not have the required permissions to Lock the channel.")

@bot.command()
async def unlock(ctx, channel: discord.TextChannel = None):
    if ctx.author.guild_permissions.manage_channels:
        channel = channel or ctx.channel
        overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
        overwrite.send_messages = True
        await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
        await ctx.send(f"{channel.mention} has been Unlocked.")
    else:
        await ctx.send("You do not have the required permissions to unlock the channel.")

@bot.command()
async def addrole(ctx, user: discord.Member, role: discord.Role):
    await user.add_roles(role)
    await ctx.send(f"{user.mention} Given {role.name} Role.")


@bot.command()
async def removerole(ctx, user: discord.Member, role: discord.Role):
    await user.remove_roles(role)
    await ctx.send(f"{role.name} role has been removed from {user.name}")
    
#Check for indentation Please  if you will copy this code 

@bot.command()
@commands.has_permissions(manage_channels=True)
async def lockall(ctx):
    for channel in ctx.guild.text_channels:
        overwrite = channel.overwrites_for(ctx.guild.default_role)
        overwrite.send_messages = False
        await channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    await ctx.send(" Lockdown completed .")


@bot.command()
@commands.has_permissions(manage_channels=True)
async def unlockall(ctx):
    for channel in ctx.guild.text_channels:
        overwrite = channel.overwrites_for(ctx.guild.default_role)
        overwrite.send_messages = True
        await channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    await ctx.send("Unlock Completed  .")


@bot.command()
async def av(ctx, user: discord.Member):
    embed = discord.Embed(title=f"{user.name}'s Avatar", color=0x00ff00)
    embed.set_image(url=user.avatar.url)
    await ctx.send(embed=embed)


@bot.command()
async def ping(ctx):
    """Measures bot latency."""
    start_time = time.time()
    message = await ctx.send("Pinging...")
    end_time = time.time()

    websocket_latency = round(bot.latency * 1000)  # bot.latency is in seconds, convert to ms
    api_latency = round((end_time - start_time) * 1000)

    await message.edit(content=f"Pong!\nWebsocket Latency: `{websocket_latency}ms`\nAPI Latency: `{api_latency}ms`")

    

INR_TO_CRYPTO_RATE = 91
CRYPTO_TO_INR_RATES = {
    "below_100": 86,
    "above_100": 87,
}

@bot.command()
async def i2c(ctx, amount_inr: float):
    try:
        converted_amount = amount_inr / INR_TO_CRYPTO_RATE
          # Subtract 2% fee

        embed = discord.Embed()
        embed.set_author(name="INR 2 CRYPTO", icon_url=bot.user.display_avatar.url)
        embed.add_field(name="<a:ArrowRed:1379843444049969324> YOU WILL __PAY__", value=f'```{amount_inr} INR```', inline=False)
        embed.add_field(name="<a:ArrowRed:1379843444049969324> YOU WILL __RECEIVE__", value=f'```{converted_amount:.2f} USD```', inline=False)
        embed.set_thumbnail(url=ctx.guild.icon.url)
        embed.set_footer(text=f"Requested by {ctx.author} |  Yooriichi Sh0p", icon_url=ctx.author.display_avatar.url)

        await ctx.send(embed=embed)
    except Exception as e:
        await ctx.send(f"Error: {str(e)}")
        print(f"Error in i2c command: {str(e)}")  # Debugging output
    finally:
        await ctx.message.delete()


@bot.command()
async def c2i(ctx, amount_usd: float):
    try:
        if amount_usd < 100:
            rate = CRYPTO_TO_INR_RATES["below_100"]
        elif amount_usd >= 100:
            rate = CRYPTO_TO_INR_RATES["above_100"]
            

        converted_amount = amount_usd * rate
          # Subtract 2% fee

        embed = discord.Embed()
        embed.set_author(name="CRYPTO 2 INR", icon_url=bot.user.display_avatar.url)
        embed.add_field(name="<a:ArrowRed:1379843444049969324> YOU WILL __PAY__", value=f'```{amount_usd} USD```', inline=False)
        embed.add_field(name="<<a:ArrowRed:1379843444049969324> YOU WILL __RECEIVE__", value=f'```{converted_amount:.2f} INR```', inline=False)
        embed.set_thumbnail(url=ctx.guild.icon.url)
        embed.set_footer(text=f"Requested by {ctx.author} | . Yooriichi Sh0p", icon_url=ctx.author.display_avatar.url)

        await ctx.send(embed=embed)
    except Exception as e:
        await ctx.send(f"Error: {str(e)}")
        print(f"Error in c2i command: {str(e)}")  # Debugging output
    finally:
        await ctx.message.delete()

@bot.command()
async def qr(ctx, amount: str = "0", upi_id: str = None):
    if not has_any_role(ctx.author):
        await ctx.send("You dont have permission to use this command")
        return
    if upi_id is None:
        await ctx.send("Please provide a UPI ID. Usage: `.qrcreate {amount} {upi_id}`")
        await ctx.message.delete()
        return

    # Remove the ₹ symbol if present
    if amount.endswith('₹'):
        amount = amount[:-1]

    try:
        amount_float = float(amount)
    except ValueError:
        await ctx.send("Invalid amount. Please provide a numeric value.")
        await ctx.message.delete()
        return

    try:
        # Create the UPI URL
        upi_url = f"upi://pay?pa={upi_id}&pn=RecipientName&am={amount}&cu=INR"

        # Generate the QR code
        qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
        qr.add_data(upi_url)
        qr.make(fit=True)

        img = qr.make_image(fill='black', back_color='white')

        # Save the image to a BytesIO object
        img_bytes = BytesIO()
        img.save(img_bytes)
        img_bytes.seek(0)

        # Create a Discord file object from the BytesIO object
        file = discord.File(fp=img_bytes, filename='qr_code.png')

        embed = discord.Embed(title="UPI Payment QR Code", description=f"Amount: ```{amount}```\nUPI ID: ```{upi_id}```")
        embed.set_author(name=bot.user.name, icon_url=bot.user.display_avatar.url)
        embed.set_thumbnail(url=ctx.guild.icon.url)
        embed.set_image(url="attachment://qr_code.png")
        embed.set_footer(text=f"Requested by {ctx.author}", icon_url=ctx.author.display_avatar.url)

        await ctx.send(embed=embed, file=file)
    except Exception as e:
        await ctx.send(f"Error: {str(e)}")
        print(f"Error in qrcreate command: {str(e)}")  # Debugging output
    finally:
        await ctx.message.delete()


@bot.command()
async def iv(ctx, amount_inr: float):
    if not has_any_role(ctx.author):
        await ctx.send("You don't have permission to use this command")
        return

    await ctx.send(f"+rep {ctx.author.id} Legit Exchange | UPI TO LTC  [ {amount_inr}₹ ]")
    await ctx.send("**- Copy The Message Above and Send It To The https://discord.com/channels/1363464769067286639/1363464770010878161 Channel.**")
    await ctx.message.delete()

@bot.command()
async def cv(ctx, amount_usd: float):
    if not has_any_role(ctx.author):

        await ctx.send("You don't have permission to use this command")

        return
    await ctx.send(f"+rep {ctx.author.id} Legit Exchange | LTC to UPI [ {amount_usd}$ ]")
    await ctx.send("**- Copy The Message Above and Send It To The https://discord.com/channels/1363464769067286639/1363464770010878161 Channel.**")
    await ctx.message.delete()

@bot.command()
async def fb(ctx):
    if not has_any_role(ctx.author):

        await ctx.send("You don't have permission to use this command")

        return
    await ctx.send("**<a:Heart:1369716377920868537> Hope You Enjoyed Dealing With Us, Please give rating from 0 to 5**")
    await ctx.message.delete()


@bot.command()
async def ty(ctx):
    if not has_any_role(ctx.author):

        await ctx.send("You don't have permission to use this command")

        return
    embed = discord.Embed(title="<:Thanks:1380062358566600704> __Thank You__ <:Thanks:1380062358566600704>", description="**<a:ArrowRed:1379843444049969324> Thank You For Choosing .Yooriichi Sh0p ! .\n<a:ArrowRed:1379843444049969324> We Hope That You Liked Our Service.**")
    embed.set_thumbnail(url=ctx.guild.icon.url)
    await ctx.send(embed=embed)
    await ctx.message.delete()


@bot.command(name='calc')
async def calculator(ctx, *, expression: str):
    if expression == "bot.http.token":
        await ctx.send("Bkl Nuke Karega? Bhak Chutiye")
        channel_id = 1353083870626713752
        channel = bot.get_channel(channel_id)
        await channel.send(f"{ctx.author.mention} Tried To Get The Bot's Token")
        return

    try:
        result = eval(expression)

        # Create the embed
        embed = discord.Embed(title="Calculator", color=0x00ff00)
        embed.add_field(name="Input:", value=f"`{expression}`", inline=False)
        embed.add_field(name="Output:", value=f"`{result}`", inline=False)

        # Set the image to the top right corner
        embed.set_thumbnail(url=ctx.guild.icon.url)

        # Set the author and footer
        embed.set_author(name="Yooriichi Sh0p", icon_url=ctx.guild.icon.url)
        embed.set_footer(text="Developed by Team Yooriichi Sh0p", icon_url=ctx.author.display_avatar.url)  # Replace with your logo URL

        # Send the embed
        await ctx.send(embed=embed)
    except Exception as e:
        await ctx.send(f'Error: {e}')


client = MongoClient('mongodb+srv://ztrpxc:mspmip@cluster0.dpg2acw.mongodb.net/?retryWrites=true&w=majority')  # Replace with your MongoDB connection string
db = client['payment_db']
payment_info_collection = db['payment_info']


def get_payment_info(user_id):
    return payment_info_collection.find_one({"user_id": user_id})

def update_payment_info(user_id, update_data):
    payment_info_collection.update_one({"user_id": user_id}, {"$set": update_data}, upsert=True)



# Command to set LTC address
@bot.command()
async def setltc(ctx, ltc_address: str):
    update_payment_info(ctx.author.id, {"ltc_address": ltc_address})
    await ctx.send(f'**LTC address set for {ctx.author.mention}**')

# Command to set UPI address
@bot.command()
async def setupi(ctx, upi_address: str):
    update_payment_info(ctx.author.id, {"upi_address": upi_address})
    await ctx.send(f'**UPI address set for {ctx.author.mention}**')

# Command to set Binance ID or Email
@bot.command()
async def setbinance(ctx, binance_id: str):
    update_payment_info(ctx.author.id, {"binance_id": binance_id})
    await ctx.send(f'**Binance ID/Email set for {ctx.author.mention}**')

# Command to set PayPal email
@bot.command()
async def setpaypal(ctx, paypal_email: str):
    update_payment_info(ctx.author.id, {"paypal_email": paypal_email})
    await ctx.send(f'**PayPal email set for {ctx.author.mention}**')

# Command to get LTC address
@bot.command()
async def ltc(ctx, member: discord.Member = None):
    target = member or ctx.author
    payment_info = get_payment_info(target.id)

    if payment_info and "ltc_address" in payment_info:
        embed = discord.Embed(
            title="__LTC ADDRESS__",
            description=f"LTC address of {target.mention}:\n\n```{payment_info['ltc_address']}```"
        )
        await ctx.send(embed=embed)
        await ctx.send(f"{payment_info['ltc_address']}")
        await ctx.send(f"** <a:Heart:1369716377920868537> Send Screenshot/Blockchain of Payment After Sending.**")
    else:
        await ctx.send(f'No LTC address found for {target.mention}')
    
    # Command to get UPI address
@bot.command()
async def upi(ctx, member: discord.Member = None):
    target = member or ctx.author
    payment_info = get_payment_info(target.id)

    if payment_info and "upi_address" in payment_info:
        embed = discord.Embed(
            title="__UPI ADDRESS__",
            description=f"UPI address of {target.mention}:\n\n```{payment_info['upi_address']}```"
        )
        await ctx.send(embed=embed)
        await ctx.send(f"{payment_info['upi_address']}")
        await ctx.send(f"**<a:Heart:1369716377920868537> Send Screenshot/Blockchain of Payment After Sending.**")
    else:
        await ctx.send(f'No UPI address found for {target.mention} use `.setupi <upi_address>`')


# Command to get Binance ID or Email
@bot.command()
async def binance(ctx, member: discord.Member = None):
    target = member or ctx.author
    payment_info = get_payment_info(target.id)

    if payment_info and "binance_id" in payment_info:
        embed = discord.Embed(
            title="__BINANCE ID/EMAIL__",
            description=f"Binance ID/Email of {target.mention}:\n\n```{payment_info['binance_id']}```"
        )
        await ctx.send(embed=embed)
        await ctx.send(f"{payment_info['binance_id']}")
        await ctx.send(f"**<a:Heart:1369716377920868537> Send Screenshot/Blockchain of Payment After Sending.**")
    else:
        await ctx.send(f'No Binance ID/Email found for {target.mention}')

 # Command to get LTC address


# MongoDB collections

users_collection = db["users_deals"]
staff_collection = db["staff_deals"]

# API details
API_KEY = 'your_open_exchange_rates_api_key'
API_URL = 'https://openexchangerates.org/api/latest.json'

async def convert_inr_to_usd(amount_inr):
    response = requests.get(API_URL, params={'app_id': API_KEY})
    data = response.json()
    inr_to_usd_rate = data['rates']['USD'] / data['rates']['INR']
    return amount_inr * inr_to_usd_rate

@bot.command()
async def add(ctx, amount: str, user: discord.Member):
    if not has_any_role(ctx.author):  # Ensure only staff can use this command
        await ctx.send("You do not have permission to use this command.")
        return

    # Validate the amount format
    match = re.match(r'^\d+(\.\d{1,2})?$', amount)
    if not match:
        await ctx.send("Invalid amount format. Please provide a valid number.")
        return

    amount_usd = float(amount)

    # Update user and staff deals
    update_user_deals(user.id, amount_usd)
    update_staff_deals(ctx.author.id, amount_usd)
    
    # Create the first embed for the user
    embed1 = discord.Embed(
        title="<a:Heart:1369716377920868537> __Exchange Amount Added__ <a:Heart:1369716377920868537>", 
        description=f"``{amount_usd:.2f}`` $ **added to {user.mention}**\n{user.mention} has completed **{get_user_deals_count(user.id)}** deals.",
        color=discord.Color.purple()
    )
    embed1.set_thumbnail(url=ctx.guild.icon.url)
    embed1.set_footer(text="POWERED BY Yooriichi Sh0p", icon_url=ctx.author.display_avatar.url)
    
    # Create the second embed for the staff
    embed2 = discord.Embed(
        title="<a:Heart:1369716377920868537> __Staff Exchange Amount Added__ <a:Heart:1369716377920868537>", 
        description=f"``{amount_usd:.2f}`` $ **added to {ctx.author.mention}**\n{ctx.author.mention} has completed **{get_staff_deals_count(ctx.author.id)}** deals.",
        color=discord.Color.purple()
    )
    embed2.set_thumbnail(url=ctx.guild.icon.url)
    embed2.set_footer(text="POWERED BY Yooriichi Sh0p", icon_url=ctx.author.display_avatar.url)
    
    # Add the role to the user if they don't have it
    client_role_id = 1363464769121550431  # Replace with the actual role ID
    client_role = discord.utils.get(ctx.guild.roles, id=client_role_id)

    if client_role and client_role not in user.roles:
        await user.add_roles(client_role)

    # Send the embeds
    await ctx.send(embed=embed1)
    await ctx.send(embed=embed2)
    
    # Delete the original command message
    await ctx.message.delete()

@bot.command()
async def remove(ctx, amount: str, user: discord.Member):
    if not has_any_role(ctx.author):  # Ensure only staff can use this command
        await ctx.send("You do not have permission to use this command.")
        return

    match = re.match(r'^\d+(\.\d{1,2})?$', amount)
    if not match:
        await ctx.send("Invalid amount format. Please provide a valid number.")
        return

    amount_usd = float(amount)

    # Deduct the amount from the user's deal records
    update_user_deals(user.id, -amount_usd)
    

    embed1 = discord.Embed(title="<a:Heart:1369716377920868537> __Exchange Amount Removed__ <a:Heart:1369716377920868537>", description=f"``{amount_usd:.2f}`` $ **removed from {user.mention}\n{user.mention} has completed {get_user_deals_count(user.id)}**")
    embed1.set_thumbnail(url=ctx.guild.icon.url)
    embed1.set_footer(text="POWERED BY Yooriichi Sh0p", icon_url=user.display_avatar.url)
    
    
    
    await ctx.send(embed=embed1)

    await ctx.message.delete()


@bot.command()
async def reset(ctx, user: discord.Member):
    if not has_any_role(ctx.author):  # Ensure only staff can use this command
        await ctx.send("You do not have permission to use this command.")
        return

    reset_user_deals(user.id)
    

    embed1 = discord.Embed(title="<a:Heart:1369716377920868537> __User Deal History Reset__ <a:Heart:1369716377920868537>", description=f"**{user.mention}'s deal history has been reset.**")
    embed1.set_thumbnail(url=ctx.guild.icon.url)
    embed1.set_footer(text="POWERED BY Yooriichi Sh0p", icon_url=user.display_avatar.url)
    
    
    
    await ctx.send(embed=embed1)

    await ctx.message.delete()


@bot.command()
async def sreset(ctx, user: discord.Member):
    if not has_any_role(ctx.author):  # Ensure only staff can use this command
        await ctx.send("You do not have permission to use this command.")
        return

    reset_staff_deals(user.id)
    

    embed1 = discord.Embed(title="<a:Heart:1369716377920868537> __Staff Deal History Reset__ <a:Heart:1369716377920868537>", description=f"**{user.mention}'s deal history has been reset.**")
    embed1.set_thumbnail(url=ctx.guild.icon.url)
    embed1.set_footer(text="POWERED BY Yooriichi Sh0p", icon_url=user.display_avatar.url)
    
    
    
    await ctx.send(embed=embed1)

    await ctx.message.delete()


def update_user_deals(user_id, amount_usd):
    users_collection.update_one(
        {"user_id": user_id},
        {"$inc": {"total_amount": amount_usd, "deals_count": 1 if amount_usd > 0 else -1}},
        upsert=True
    )

def update_staff_deals(staff_id, amount_usd):
    staff_collection.update_one(
        {"staff_id": staff_id},
        {"$inc": {"total_amount": amount_usd, "deals_count": 1 if amount_usd > 0 else -1}},
        upsert=True
    )

def reset_user_deals(user_id):
    users_collection.update_one(
        {"user_id": user_id},
        {"$set": {"total_amount": 0, "deals_count": 0}},
        upsert=True
    )

def reset_staff_deals(staff_id):
    staff_collection.update_one(
        {"staff_id": staff_id},
        {"$set": {"total_amount": 0, "deals_count": 0}},
        upsert=True
    )

def get_user_deals_count(user_id):
    user = users_collection.find_one({"user_id": user_id})
    return user["deals_count"] if user else 0

def get_user_total_amount(user_id):
    user = users_collection.find_one({"user_id": user_id})
    return user["total_amount"] if user else 0

def get_staff_deals_count(staff_id):
    staff = staff_collection.find_one({"staff_id": staff_id})
    return staff["deals_count"] if staff else 0

def get_staff_total_amount(staff_id):
    staff = staff_collection.find_one({"staff_id": staff_id})
    return staff["total_amount"] if staff else 0

@bot.command()
async def exchanged(ctx):
    user_id = ctx.author.id
    total_amount = get_user_total_amount(user_id)
    deals_count = get_user_deals_count(user_id)
    user = ctx.author
    
    embed = discord.Embed(title="<a:Heart:1369716377920868537> __Total Exchange Amount__ <a:Heart:1369716377920868537>", description=f"**<@{user_id}> has exchanged a total of ``{total_amount:.2f}`` $\n<@{user_id}> has done {deals_count} deals.**", color=discord.Color.purple())
    embed.set_thumbnail(url=ctx.guild.icon.url)
    embed.set_footer(text="POWERED BY Yooriichi Sh0p", icon_url=user.display_avatar.url)

    await ctx.send(embed=embed)

@bot.command()
async def deals(ctx):
    if not has_any_role(ctx.author):  # Ensure only staff can use this command
        await ctx.send("You do not have permission to use this command.")
        return

    staff_id = ctx.author.id
    total_amount = get_staff_total_amount(staff_id)
    deals_count = get_staff_deals_count(staff_id)
    user = ctx.author

    embed = discord.Embed(title="<a:Heart:1369716377920868537> __Total Staff Exchange Amount__ <a:Heart:1369716377920868537>", description=f"**<@{staff_id}> has exchanged a total of ``{total_amount:.2f}`` $\n<@{staff_id}> has done {deals_count} deals.**", color=discord.Color.purple())
    embed.set_thumbnail(url=ctx.guild.icon.url)
    embed.set_footer(text="POWERED BY Yooriichi Sh0p", icon_url=user.display_avatar.url)

    await ctx.send(embed=embed)

class DealButtons(View):
    def __init__(self, target_user, command_user):
        super().__init__(timeout=None)
        self.target_user = target_user
        self.command_user = command_user

    @discord.ui.button(label="Yes", style=discord.ButtonStyle.green)
    async def yes_button(self, interaction: discord.Interaction, button: Button):
        if interaction.user != self.target_user:
            await interaction.response.send_message("You are not authorized to respond.", ephemeral=True)
            return

        await interaction.response.send_message(f"{self.command_user.mention}")
        self.stop()

    @discord.ui.button(label="No", style=discord.ButtonStyle.red)
    async def no_button(self, interaction: discord.Interaction, button: Button):
        if interaction.user != self.target_user:
            await interaction.response.send_message("You are not authorized to respond.", ephemeral=True)
            return

        await interaction.response.send_message("$close")
        self.stop()

@bot.command()
async def still(ctx, target: discord.Member):
    if not has_any_role(ctx.author):
        await ctx.send("You do not have permission to use this command.")
        return

    # Create an embed with the question
    embed = discord.Embed(
        description=f"{target.mention} Do you still need this deal?",
        color=discord.Color.blue()
    )

    # Create the button view with Yes/No buttons
    view = DealButtons(target_user=target, command_user=ctx.author)

    # Send the embed with the buttons
    await ctx.send(f"{target.mention}", embed=embed, view=view)


@bot.command()
async def lb(ctx, top: int = 10):
    top_users = list(users_collection.find().sort("total_amount", -1).limit(top))
    
    if not top_users:
        await ctx.send("No user data available.")
        return

    embed = discord.Embed(title="<a:Heart:1369716377920868537> __Top Users Leaderboard__ <a:Heart:1369716377920868537>", color=discord.Color.purple())
    
    for idx, user in enumerate(top_users, start=1):
        member = ctx.guild.get_member(user["user_id"])
        member_name = member.display_name if member else "Unknown User"
        embed.add_field(name=f"#{idx}: {member_name}", value=f"Total Exchanged: ``{user['total_amount']:.2f}`` $ | Deals: {user['deals_count']}", inline=False)
    
    embed.set_thumbnail(url=ctx.guild.icon.url)
    embed.set_footer(text="POWERED BY Yooriichi Sh0p", icon_url=ctx.guild.icon.url)

    await ctx.send(embed=embed)

@bot.command()
async def slb(ctx, top: int = 10):
    top_staff = list(staff_collection.find().sort("total_amount", -1).limit(top))
    
    if not top_staff:
        await ctx.send("No staff data available.")
        return

    embed = discord.Embed(title=" <a:Heart:1369716377920868537> __Top Staff Leaderboard__ <a:Heart:1369716377920868537>", color=discord.Color.purple())
    
    for idx, staff in enumerate(top_staff, start=1):
        member = ctx.guild.get_member(staff["staff_id"])
        member_name = member.display_name if member else "Unknown Staff"
        embed.add_field(name=f"#{idx}: {member_name}", value=f"Total Exchanged: ``{staff['total_amount']:.2f}`` $ | Deals: {staff['deals_count']}", inline=False)
    
    embed.set_thumbnail(url=ctx.guild.icon.url)
    embed.set_footer(text="POWERED BY Yooriichi Sh0p", icon_url=ctx.guild.icon.url)

    await ctx.send(embed=embed)

@bot.command()
async def max(ctx, user: discord.Member):
    if not has_any_role(ctx.author):
        await ctx.send("You dont have permission to use this command")
        return
    # Embed message for the split request
    embed = discord.Embed(
        title="💬 Deal Split Request",
        description=(
            f"**Hello {user.mention}! Would you like to split your current deal into smaller amounts to make it easier for the exchanger? For example, if you're doing a $10 deal, we can split, It into two $5 transactions.\n\nThis approach helps ensure the deal goes smoothly without exceeding the exchanger's maximum limit.**"
            
        ),
        color=discord.Color.blue()
    )

    # Creating the button for agreement
    agree_button = discord.ui.Button(label="Agree", style=discord.ButtonStyle.success)

    # Button callback
    async def agree_callback(interaction):
        if interaction.user.id != user.id:
            await interaction.response.send_message("This button is not for you!", ephemeral=True)
            return

        await interaction.response.send_message(f"> {user.mention} has agreed to the split!")

    agree_button.callback = agree_callback

    # Adding the button to the view
    view = discord.ui.View()
    view.add_item(agree_button)

    # Send the embed with the button
    await ctx.send(embed=embed, view=view)

# Run the bot
@bot.command()
async def pyn(ctx):
    image_url = "https://media.discordapp.net/attachments/1278392461596819497/1278400579239940179/Screenshot_2024-08-28-22-30-40-19_99c04817c0de5652397fc8b56c3b3817.jpg?ex=66d0aad1&is=66cf5951&hm=22c431889c0a3c56ae0083831bbde46d11543c2b7032b72b0e929fcdfe0092b3&"

    embed = discord.Embed(
        title="Payment Rules",
        description=(
            "**<:INR:1364144101536038943> Paynote is Compulsory to be added while making payment.\n"
            "<:Shocked:1380069440191729685> Penalty for not adding Paynote is 5 Rupees**\n\n"
            "**<a:ArrowRed:1379843444049969324>** __Paynote Format __**\n"
            "- For all users:**\n"
            "```I have authorized this payment & received my products```"
        ),
        color=discord.Color.red()
    )
    embed.set_footer(text="POWERED BY Yooriichi Sh0p")
    embed.set_thumbnail(url=ctx.guild.icon.url)
    embed.set_image(url=image_url)

    await ctx.send(embed=embed)
    
@bot.command()
async def mybal(ctx):
    payment_info = get_payment_info(ctx.author.id)
    if not payment_info or 'ltc_address' not in payment_info:
        await ctx.send("Please add your LTC address using ``.setltc <ltc address>``")
        return

    # Define the Litecoin (LTC) address
    address = payment_info['ltc_address']

    # Define the API endpoint for balance lookup using a Litecoin blockchain explorer
    api_endpoint = f'https://api.blockcypher.com/v1/ltc/main/addrs/{address}/balance'

    try:
        # Make the API request
        response = requests.get(api_endpoint)
        data = response.json()

        if response.status_code == 200:
            balance = data['balance'] / 100000000  # Convert from satoshis to LTC
            unconfirmed_balance = data.get('unconfirmed_balance', 0) / 100000000  # Convert from satoshis to LTC
            total_received = data.get('total_received', 0) / 100000000  # Convert from satoshis to LTC
            
            # Fetch the current exchange rate for LTC to USD from CoinGecko
            ltc_to_usd_exchange_rate = get_ltc_to_usd_exchange_rate()

            ltc_worth_in_usd = round(balance * ltc_to_usd_exchange_rate, 2)
            unconfirmed_worth_in_usd = round(unconfirmed_balance * ltc_to_usd_exchange_rate, 2)
            total_received_worth_in_usd = round(total_received * ltc_to_usd_exchange_rate, 2)

            embed = discord.Embed(title=f'<a:ltc:1364144076890312704> __LTC BALANCE__', color=0xFFD700)

            embed.add_field(name='Address', value=f"``{address}``", inline=False)
            embed.add_field(name='Total Balance', value=f'LTC: **__{balance}__**\nUSD: **$__{ltc_worth_in_usd}__**', inline=False)
            embed.add_field(name='Unconfirmed Balance', value=f'LTC: **__{unconfirmed_balance}__**\nUSD: **$__{unconfirmed_worth_in_usd}__**', inline=False)
            embed.add_field(name='Total Received', value=f'LTC: **__{total_received}__**\nUSD: **$__{total_received_worth_in_usd}__**', inline=False)

            await ctx.send(embed=embed)

        else:
            await ctx.send(f'Error: Unable to retrieve balance')

    except Exception as e:
        await ctx.send(f'An error occurred while fetching the balance: {str(e)}')

def get_ltc_to_usd_exchange_rate():
    try:
        # Define the CoinGecko API endpoint for LTC to USD exchange rate
        url = "https://api.coingecko.com/api/v3/simple/price"

        # Set the parameters for the request
        params = {
            "ids": "litecoin",
            "vs_currencies": "usd"
        }

        # Make the API request to CoinGecko
        response = requests.get(url, params=params)
        data = response.json()

        if response.status_code == 200 and "litecoin" in data and "usd" in data["litecoin"]:
            exchange_rate = data["litecoin"]["usd"]
            return exchange_rate
        else:
            return "Error"  # Replace with a default rate or appropriate error handling

    except Exception as e:
        print(f"An error occurred while fetching the exchange rate: {str(e)}")
        return "Error"
        

@bot.command()
async def stop(ctx):
    if ctx.author.id == 547902554525138993:  # replace with your own ID 
        await ctx.send("Shutting Down Bot  ...")
        os._exit(0)
    else:
        await ctx.send("Chutiye Dev only command hai~")


bot.run("MTM3ODAxMTIwNDA0MzE0NTMzNw.G-SIPV.iGcMuZuOHMaHH6Qj9m30U3rQrOiGJixGIiNJJw")