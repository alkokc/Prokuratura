import random
import discord
from discord.ext import commands
from discord import app_commands

TOKEN = "MTUwODM1OTI0OTE5MTc2ODA2NA.G9c1UK.5HqQeX1zqmp_37LEQE_fdQt7FPdTo1yDD6JSRo"

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Zsynchronizowano {len(synced)} komend.")
    except Exception as e:
        print(e)

    print(f"Zalogowano jako {bot.user}")


@bot.tree.command(name="przypisz", description="Losuje referenta")
@app_commands.describe(numer="Numer sprawy")
async def przypisz(interaction: discord.Interaction, numer: int):

    guild = interaction.guild

    ppo_role = discord.utils.get(guild.roles, name="PPO")
    asesor_role = discord.utils.get(guild.roles, name="Asesor Prokuratury")

    if not ppo_role or not asesor_role:
        await interaction.response.send_message(
            "Nie znaleziono wymaganych ról.",
            ephemeral=True
        )
        return

    ppo_members = [m for m in ppo_role.members if not m.bot]
    asesor_members = [m for m in asesor_role.members if not m.bot]

    wszyscy = ppo_members + asesor_members

    if not wszyscy:
        await interaction.response.send_message(
            "Brak osób do losowania.",
            ephemeral=True
        )
        return

    referent = random.choice(wszyscy)

    sygnatura = f"3041-2.Ds.{numer}.2026"

    if asesor_role in referent.roles:

        nadzorujacy = random.choice(ppo_members)

        tekst = (
            f"## Zarządzenie\n\n"
            f"- zapisać sprawę w repertorium pod sygnaturą akt "
            f"**{sygnatura}**\n\n"
            f"- Przydzielić do sprawy w charakterze referenta "
            f"asesora prok. {referent.mention} "
            f"pod nadzorem prok. {nadzorujacy.mention}"
        )

    else:

        tekst = (
            f"## Zarządzenie\n\n"
            f"- zapisać sprawę w repertorium pod sygnaturą akt "
            f"**{sygnatura}**\n\n"
            f"- Przydzielić do sprawy w charakterze referenta "
            f"prok. {referent.mention}"
        )

    await interaction.response.send_message(tekst)


bot.run(TOKEN)

TOKEN = "MTUwODM1OTI0OTE5MTc2ODA2NA.G9c1UK.5HqQeX1zqmp_37LEQE_fdQt7FPdTo1yDD6JSRo"