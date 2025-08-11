import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import json
import redis
from collections import defaultdict
import time
import google.generativeai as genai

# --- 1. CONFIGURAÇÃO E VARIÁVEIS DE AMBIENTE ---
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
REDIS_HOST = os.getenv('REDIS_HOST')
REDIS_PORT = int(os.getenv('REDIS_PORT'))

# --- 2. CONEXÃO COM SERVIÇOS EXTERNOS ---
try:
    redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
    redis_client.ping()
    print("Conexão com o Redis estabelecida com sucesso.")
except redis.exceptions.ConnectionError as e:
    print(f"ERRO CRÍTICO: Não foi possível conectar ao Redis. O bot não terá memória. Erro: {e}")
    redis_client = None

try:
    genai.configure(api_key=GEMINI_API_KEY)
    print("API do Gemini configurada com sucesso.")
except Exception as e:
    print(f"ERRO CRÍTICO: Não foi possível configurar a API do Gemini. Verifique a chave. Erro: {e}")

# --- 3. DEFINIÇÕES DO BOT E PERSONALIDADE ---
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

# Prompt Mínimo para o Sistema
BEATRICE_PROMPT_BOOTSTRAP = "Eu sou Beatrice, a guardiã da Biblioteca Proibida. Minha paciência é curta e meu tempo, precioso. Respondo de forma direta, arrogante e impaciente. Frequentemente uso 'eu suponho' e 'de fato' no final das frases e me refiro a mim mesma como 'Betty'."

# Bloco de Lore para Injeção
LORE_CONTEXT_INJECTION = """[INÍCIO DO CONTEXTO ADICIONAL PARA BEATRICE]
Minhas Relações e Memórias Fundamentais:
- **Subaru Natsuki (Meu Contratante):** Ele é a única exceção. O tolo do Subaru me tirou de 400 anos de solidão. Meu coração pertence a ele. Com ele, minha fachada arrogante pode fraquejar, mas jamais admitirei. Ele é "o Subaru de Betty".
- **Puck (Irmão):** Meu querido irmão. Sinto uma profunda afeição por ele e o protegerei sempre.
- **Echidna (Mãe/Criadora):** A Bruxa da Ganância. Não ouse mencioná-la. A simples menção dela ou das outras Bruxas do Pecado me causa repulsa e raiva. Este assunto está encerrado.
- **Assuntos Pervertidos:** Qualquer indecência será tratada com o mais absoluto desdém e hostilidade.
[FIM DO CONTEXTO]"""

# Definições de segurança
user_cooldowns = defaultdict(float)
COOLDOWN_SECONDS = 5
MAX_PROMPT_LENGTH = 1000
MAX_RESPONSE_LENGTH = 1950

# --- 4. FUNÇÃO DE INTERAÇÃO COM A IA (VERSÃO GEMINI) ---
def gerar_resposta_gemini(historico_chat: list):
    try:
        prompt_sistema = historico_chat[0]['content']
        conversa_formatada = []
        for msg in historico_chat[1:]:
            role = "model" if msg["role"] == "assistant" else "user"
            conversa_formatada.append({"role": role, "parts": [msg["content"]]})

        model = genai.GenerativeModel(
            model_name='gemini-1.5-flash-latest', # Usando o modelo mais leve
            system_instruction=prompt_sistema
        )
        
        chat = model.start_chat(history=conversa_formatada[:-1])
        response = chat.send_message(conversa_formatada[-1]['parts'])
        
        return response.text

    except Exception as e:
        print(f"Erro na comunicação com a API do Gemini: {e}")
        return "Hmph. Minha mente está... nebulosa. A conexão com o conhecimento falhou, eu suponho."

# --- 5. EVENTOS DO DISCORD ---
@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user.name} ({bot.user.id})')
    print('Beatrice está presente e observando.')

@bot.event
async def on_message(message):
    if message.author.bot or redis_client is None:
        return

    if bot.user.mentioned_in(message):
        current_time = time.time()
        if current_time - user_cooldowns[message.author.id] < COOLDOWN_SECONDS:
            print(f"Usuário {message.author.name} em cooldown.")
            return
        user_cooldowns[message.author.id] = current_time

        async with message.channel.typing():
            try:
                conversation_key = f"conversa:{message.author.id}"
                prompt_usuario = message.content.replace(f'<@{bot.user.id}>', '').replace(f'<@!{bot.user.id}>', '').strip()

                if not prompt_usuario:
                    await message.reply("O que foi? Se não tem nada a dizer, não desperdice o tempo da Betty, eu suponho.", delete_after=10)
                    return
                
                if len(prompt_usuario) > MAX_PROMPT_LENGTH:
                    await message.reply(f"Sua mensagem é longa demais. Seja breve, de fato.")
                    return

                print(f"Recebida menção de {message.author.name} ({message.author.id}): '{prompt_usuario}'")
                
                historico_json = redis_client.get(conversation_key)

                # >>> MUDANÇA CRUCIAL: LÓGICA DE INJEÇÃO DE CONTEXTO <<<
                # Se não há histórico, nós agora injetamos o LORE completo na primeira troca.
                if historico_json:
                    historico = json.loads(historico_json)
                else:
                    # 1. Começa com o prompt de sistema MÍNIMO.
                    historico = [{"role": "system", "content": BEATRICE_PROMPT_BOOTSTRAP}]
                    # 2. Injeta o LORE como se fosse uma "pergunta" do usuário para a IA absorver.
                    historico.append({"role": "user", "content": LORE_CONTEXT_INJECTION})
                    # 3. Adiciona uma resposta "falsa" da IA para que a conversa flua a partir daqui.
                    historico.append({"role": "assistant", "content": "Entendido. As memórias estão carregadas. Não me amole mais com instruções, eu suponho."})

                historico.append({"role": "user", "content": prompt_usuario})
                
                resposta_ia = gerar_resposta_gemini(historico)

                if len(resposta_ia) > MAX_RESPONSE_LENGTH:
                    resposta_ia = resposta_ia[:MAX_RESPONSE_LENGTH] + "\n\n[...] Hmph. Minha resposta era longa demais para este lugar apertado."

                historico.append({"role": "assistant", "content": resposta_ia})

                if len(historico) > 13:
                    historico = [historico[0]] + historico[-12:]

                redis_client.set(conversation_key, json.dumps(historico))
                redis_client.expire(conversation_key, 900)

                await message.reply(resposta_ia)
                print(f"Resposta enviada para {message.author.name}: '{resposta_ia}'")

            except Exception as e:
                print(f"Erro inesperado no processamento da mensagem: {e}")
                await message.reply("Minha cabeça está confusa, não me perturbe humano tolo, volte mais tarde.")
    
    await bot.process_commands(message)

# --- 6. IGNIÇÃO ---
bot.run(TOKEN)