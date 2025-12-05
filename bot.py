import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

bot = commands.Bot(command_prefix="!", intents=intents)


# זיהוי לינקים של דיסקורד
INVITE_REGEX = r"(https?:\/\/)?(www\.)?(discord\.gg|discord\.com\/invite)\/[A-Za-z0-9]+"


@bot.event
async def on_ready():
    print(f"Bot is online as {bot.user}")


@bot.event
async def on_message(message):
    # לא לטפל בהודעות של הבוט עצמו
    if message.author == bot.user:
        return

    # האם הוא שלח קישור של שרת דיסקורד?
    if re.search(INVITE_REGEX, message.content):
        try:
            # מחיקת ההודעה
            await message.delete()

            # משך טיימאוט – כאן 10 דקות (אפשר לשנות)
            duration = timedelta(minutes=30)

            await message.author.timeout(duration, reason="שליחת קישור לשרת דיסקורד אחר")
            print(f"Timed out {message.author} for sending a discord invite.")

        except Exception as e:
            print(f"Cannot timeout/delete message: {e}")

    # לא לשכוח לעבד פקודות
    await bot.process_commands(message)


bot.run(os.getenv("DISCORD_TOKEN"))