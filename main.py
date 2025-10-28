from keep_alive import keep_alive
import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import openai
import asyncio

keep_alive()
load_dotenv()
TOKEN = os.getenv("discord_token")
openai.api_key = os.getenv("openai_api_key")

# Initialize bot with message content intent
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} ({bot.user.id})')
    print('------')

# Function to get response from OpenAI Chat API
def get_response_from_llm(question):
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": (
                "You are a physics tutor. When writing equations or symbols, use plain text "
                "with Unicode characters for readability in Discord. Examples:\n"
                " - Superscripts: ² ³ ⁻¹ (E = mc², F = Gm₁m₂/r²)\n"
                " - Subscripts: ₁ ₂ ₃ (m₁, v₂)\n"
                " - Greek letters: α β γ Δ λ θ π\n"
                " - Fractions: ½, ¼, ¾, or simple division (like v = d/t)\n"
                "Avoid LaTeX, code blocks, or ^ for exponents."
            )},
            {"role": "user", "content": question},
        ],
        max_tokens=1000
    )
    return response.choices[0].message.content.strip()

@bot.command()
async def ask(ctx, *, question):
    response = await asyncio.to_thread(get_response_from_llm, question)
    await ctx.send(response)


if __name__ == "__main__":
    bot.run(TOKEN)