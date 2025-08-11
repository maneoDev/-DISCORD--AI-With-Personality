======================================================================
                      Bot Beatrice - README.txt
======================================================================

Um bot avançado para Discord que utiliza a API do Google Gemini para
incorporar a personalidade complexa e fiel da personagem Beatrice, do
anime Re:Zero. O bot possui memória de curto prazo, segurança contra
spam e a capacidade de interagir de forma dinâmica e contextual com
os usuários.


###################
###   FEATURES  ###
###################

* IA com Personalidade Profunda: Utiliza um prompt detalhado e a API do
  Gemini (1.5 Flash ou 1.5 Pro) para simular a personalidade "tsundere"
  da Beatrice, incluindo suas relações, traumas e tiques verbais.

* Memória de Curto Prazo: Usa um banco de dados Redis para manter o
  histórico de conversas individuais com cada usuário, permitindo
  interações contextuais. A memória expira após 15 minutos de inatividade.

* Segurança e Anti-Abuso:
  - Rate Limiting (Cooldown): Impede que um mesmo usuário faça requisições
    em excesso, prevenindo spam e sobrecarga da API.
  - Validação de Comprimento: Recusa mensagens de entrada muito longas e
    trunca as respostas da IA para não exceder o limite de 2000 caracteres
    do Discord.

* Arquitetura Desacoplada: Executa como um processo autônomo,
  independente do editor de código, podendo ser iniciado por um script.


######################
###   ARQUITETURA  ###
######################

Este bot utiliza a seguinte pilha de tecnologias:
* Linguagem: Python 3.8+
* Biblioteca Discord: discord.py
* Motor da IA: API do Google Gemini
* Banco de Dados de Memória: Redis (executado via Docker)
* Gerenciamento de Dependências: venv
* Gerenciamento de Segredos: python-dotenv


#######################################
###   INSTALAÇÃO E CONFIGURAÇÃO     ###
#######################################

Siga estes passos para configurar o ambiente e executar o bot.

--------------------
1. PRÉ-REQUISITOS
--------------------
* Python 3.8 ou superior (https://www.python.org/downloads/)
* Docker Desktop (https://www.docker.com/products/docker-desktop/)
* Conta Google com uma Chave de API do Gemini (https://aistudio.google.com/app/apikey)


-------------------------
2. CONFIGURAÇÃO DO PROJETO
-------------------------

a) Clone ou baixe o código para uma pasta.

b) Crie e Ative o Ambiente Virtual (venv):
   Abra o terminal na pasta do projeto.

   # Para criar o venv (só precisa fazer uma vez):
   python -m venv venv

   # Para ativar (no PowerShell):
   .\venv\Scripts\Activate.ps1

   # Para ativar (no CMD):
   venv\Scripts\activate.bat

c) Instale as Dependências:
   Crie um arquivo chamado 'requirements.txt' com o seguinte conteúdo:
   
   discord.py
   python-dotenv
   redis
   google-generativeai

   Em seguida, com o venv ativado, instale tudo com o comando:
   pip install -r requirements.txt


----------------------------------
3. CONFIGURAÇÃO DOS SERVIÇOS EXTERNOS
----------------------------------
Inicie o Redis com Docker. Abra seu terminal e execute:

docker run -d --name redis-beatrice -p 6379:6379 redis/redis-stack:latest


--------------------------------
4. VARIÁVEIS DE AMBIENTE (.env)
--------------------------------
Crie um arquivo chamado '.env' na raiz do projeto e preencha com suas chaves:

# .env.example

# Token do seu bot no Portal de Desenvolvedores do Discord
DISCORD_TOKEN=SEU_TOKEN_AQUI

# Chave de API gerada no Google AI Studio
GEMINI_API_KEY=SUA_CHAVE_GEMINI_AQUI

# Endereço do seu contêiner Redis (se estiver rodando localmente)
REDIS_HOST=localhost

# Porta do seu contêiner Redis (padrão do comando Docker acima)
REDIS_PORT=6379


###########################
###   EXECUTANDO O BOT  ###
###########################

Com o ambiente virtual ativado ('(venv)' aparecendo no terminal),
você pode iniciar o bot.

1. Manualmente (via Terminal):
-------------------------------
   python main.py


2. Automatizado (via Script .bat no Windows):
-----------------------------------------------
   Crie um arquivo 'iniciar_bot.bat' com o conteúdo abaixo:

   @echo off
   title Beatrice Bot
   
   echo Ativando o ambiente virtual...
   call venv\Scripts\activate.bat
       
   echo Iniciando o bot Beatrice...
   python main.py
       
   pause

   Para iniciar o bot, basta dar um duplo clique neste arquivo.


#############################
###   ESTRUTURA DO PROJETO  ###
#############################

/seu-projeto/
|
+-- venv/
+-- main.py
+-- iniciar_bot.bat
+-- requirements.txt
+-- .env
+-- README.md