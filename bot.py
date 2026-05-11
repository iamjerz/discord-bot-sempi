import os
import discord

from dotenv import load_dotenv
from discord.ext import commands

from api import (
    get_daily_rank,
    get_weekly_rank,
    get_monthly_rank,
    get_cumulative_rank,
    get_clan_points
)

# Load ENV
load_dotenv()

TOKEN = os.getenv("TOKEN")

# Discord setup
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="#",
    intents=intents
)

# -----------------------------------
# READY EVENT
# -----------------------------------

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

# -----------------------------------
# DAILY COMMAND
# -----------------------------------

@bot.command()
async def daily(ctx):

    try:

        data = get_daily_rank()

        rankings = data["data"]["rankings_data"]

        msg = "🏆 DAILY CLAN RANKINGS\n\n"

        for clan in rankings[:10]:

            msg += (
                f"#{clan['ranking']} "
                f"{clan['clan_name']} "
                f"- {clan['clan_points']} pts\n"
            )

        await ctx.send(msg)

    except Exception as e:
        print(e)
        await ctx.send("Failed to fetch daily rankings.")

# -----------------------------------
# WEEKLY COMMAND
# -----------------------------------

@bot.command()
async def weekly(ctx):

    try:

        data = get_weekly_rank()

        rankings = data["data"]["rankings_data"]

        msg = "🏆 WEEKLY CLAN RANKINGS\n\n"

        for clan in rankings[:10]:

            msg += (
                f"#{clan['ranking']} "
                f"{clan['clan_name']} "
                f"- {clan['clan_points']} pts\n"
            )

        await ctx.send(msg)

    except Exception as e:
        print(e)
        await ctx.send("Failed to fetch weekly rankings.")

# -----------------------------------
# MONTHLY COMMAND
# -----------------------------------

@bot.command()
async def monthly(ctx):

    try:

        data = get_monthly_rank()

        rankings = data["data"]["rankings_data"]

        msg = "🏆 MONTHLY CLAN RANKINGS\n\n"

        for clan in rankings[:10]:

            msg += (
                f"#{clan['ranking']} "
                f"{clan['clan_name']} "
                f"- {clan['clan_points']} pts\n"
            )

        await ctx.send(msg)

    except Exception as e:
        print(e)
        await ctx.send("Failed to fetch monthly rankings.")
# -----------------------------------
# CUMULATIVE COMMAND
# -----------------------------------

@bot.command()
async def cumulative(ctx):

    try:

        data = get_monthly_rank()

        rankings = data["data"]["rankings_data"]

        msg = "🏆 CUMULATIVE CLAN RANKINGS\n\n"

        for clan in rankings[:10]:

            msg += (
                f"#{clan['ranking']} "
                f"{clan['clan_name']} "
                f"- {clan['clan_points']} pts\n"
            )

        await ctx.send(msg)

    except Exception as e:
        print(e)
        await ctx.send("Failed to fetch cumulative rankings.")

# -----------------------------------
# CUMULATIVE COMMAND
# -----------------------------------

@bot.command()
async def compare(ctx):

    try:

        data = get_clan_points()

        game_date = data["game_date"]
        clans = data["clans"]

        trg = clans.get("TRGPH", 0)
        sempi = clans.get("SEMPITERNITY", 0)
        esport = clans.get("eSport-PH", 0)

        diff_trg = trg - sempi
        diff_esport = esport - sempi

        msg = f"""
🏆 Clan Point Comparison
📅 Date: {game_date}

TRGPH: {trg:,}
SEMPITERNITY: {sempi:,}
eSport-PH: {esport:,}

📊 Differences

SEMPITERNITY → TRGPH:
{diff_trg:,} pts

SEMPITERNITY → eSport-PH:
{diff_esport:,} pts
"""

        await ctx.send(msg)

    except Exception as e:
        print(e)
        await ctx.send("Failed to compare clan points.")
# -----------------------------------
# RUN BOT
# -----------------------------------

bot.run(TOKEN)