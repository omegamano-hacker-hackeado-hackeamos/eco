import discord
import google.generativeai as genai

# ===== CONFIG =====
DISCORD_TOKEN = ""
GEMINI_API_KEY = ""

genai.configure(api_key=GEMINI_API_KEY)

# --- DETECTOR DE MODELO ---
print("🔍 Procurando modelos disponíveis...")
model_to_use = 'gemini-pro' # Padrão de segurança

try:
    models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
    if models:
        # Tenta pegar o 1.5-flash, se não tiver, pega o primeiro da lista
        flash_models = [m for m in models if "1.5-flash" in m]
        model_to_use = flash_models[0] if flash_models else models[0]
    print(f"✅ Modelo selecionado: {model_to_use}")
except Exception as e:
    print(f"❌ Erro ao listar modelos: {e}. Usando padrão gemini-pro.")

# Configuração do Modelo
model = genai.GenerativeModel(
    model_name=model_to_use,
    system_instruction="Você é um bot ecológico do Discord. Responda de forma curta e divertida sobre meio ambiente."
)

# Configuração do Discord
intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f"🌱 Bot ligado como {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.content.startswith("!eco"):
        pergunta = message.content[4:].strip()
        
        try:
            async with message.channel.typing():
                response = model.generate_content(pergunta)
                await message.reply(response.text)
        except Exception as e:
            print(f"Erro ao gerar: {e}")
            await message.reply("🌵 Tive um problema técnico. Tente perguntar de novo!")

bot.run("")