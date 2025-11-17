# 🤖 Beatrice Bot (Re:Zero) para Discord

> Um bot avançado para Discord que utiliza a API do Google Gemini para incorporar a personalidade complexa e fiel da personagem Beatrice, do anime Re:Zero. O bot possui memória de curto prazo, segurança contra spam e a capacidade de interagir de forma dinâmica e contextual com os usuários.

## ✨ Features

  * **IA com Personalidade Profunda:** Utiliza um prompt detalhado e a API do Gemini (1.5 Flash ou 1.5 Pro) para simular a personalidade "tsundere" da Beatrice, incluindo suas relações, traumas e tiques verbais.
  * **Memória de Curto Prazo:** Usa um banco de dados Redis para manter o histórico de conversas individuais com cada usuário, permitindo interações contextuais. A memória expira após 15 minutos de inatividade.
  * **Segurança e Anti-Abuso:**
      * **Rate Limiting (Cooldown):** Impede que um mesmo usuário faça requisições em excesso, prevenindo spam e sobrecarga da API.
      * **Validação de Comprimento:** Recusa mensagens de entrada muito longas e trunca as respostas da IA para não exceder o limite de 2000 caracteres do Discord.
  * **Arquitetura Desacoplada:** Executa como um processo autônomo, independente do editor de código, podendo ser iniciado por um script.

## 🚀 Tecnologias (Stack)

<p align="center"\>
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white](https://www.google.com/search?q=https://img.shields.io/badge/Python-3776AB%3Fstyle%3Dfor-the-badge%26logo%3Dpython%26logoColor%3Dwhite)" alt="Python"\>
<img src="https://img.shields.io/badge/discord.py-5865F2?style=for-the-badge\&logo=discord\&logoColor=white](https://www.google.com/search?q=https://img.shields.io/badge/discord.py-5865F2%3Fstyle%3Dfor-the-badge%26logo%3Ddiscord%26logoColor%3Dwhite)" alt="discord.py"\>
<img src="https://img.shields.io/badge/Google\_Gemini-4285F4?style=for-the-badge\&logo=google-gemini\&logoColor=white](https://www.google.com/search?q=https://img.shields.io/badge/Google_Gemini-4285F4%3Fstyle%3Dfor-the-badge%26logo%3Dgoogle-gemini%26logoColor%3Dwhite)" alt="Google Gemini"\>
<img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge\&logo=redis\&logoColor=white](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)" alt="Redis"\>
<img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge\&logo=docker\&logoColor=white](https://www.google.com/search?q=https://img.shields.io/badge/Docker-2496ED%3Fstyle%3Dfor-the-badge%26logo%3Ddocker%26logoColor%3Dwhite)" alt="Docker"\>
</p\>

## ⚙️ Instalação e Configuração

Siga estes passos para configurar o ambiente e executar o bot.

### 1. Pré-requisitos

  * *Python 3.8+** ([Download](https://www.python.org/downloads/))
  * **Docker Desktop** ([Download](https://www.docker.com/products/docker-desktop/))
  * **Conta Google** com uma Chave de API do Gemini ([Obter Chave](https://aistudio.google.com/app/apikey))

### 2\. Configuração do Projeto

**a) Clone ou baixe o código para uma pasta.**

**b) Crie e Ative o Ambiente Virtual (venv):**

Abra o terminal na pasta do projeto.

```bash
# Para criar o venv (só precisa fazer uma vez):
python -m venv venv

# Para ativar (no PowerShell):
.\venv\Scripts\Activate.ps1

# Para ativar (no CMD ou Git Bash):
venv\Scripts\activate
```

**c) Instale as Dependências:**

Crie um arquivo chamado `requirements.txt` com o seguinte conteúdo:

```text
discord.py
python-dotenv
redis
google-generativeai
```

Em seguida, com o `venv` ativado, instale tudo com o comando:

```bash
pip install -r requirements.txt
```

### 3. Configuração dos Serviços Externos (Redis)

Inicie o Docker Desktop. Em seguida, abra seu terminal e execute o comando abaixo para iniciar o contêiner do Redis:

```bash
docker run -d --name redis-beatrice -p 6379:6379 redis/redis-stack:latest
```

### 4. Variáveis de Ambiente (.env)

Crie um arquivo chamado `.env` na raiz do projeto e preencha com suas chaves:

```ini
# .env

# Token do seu bot no Portal de Desenvolvedores do Discord
DISCORD_TOKEN=SEU_TOKEN_AQUI

# Chave de API gerada no Google AI Studio
GEMINI_API_KEY=SUA_CHAVE_GEMINI_AQUI

# Endereço do seu contêiner Redis (se estiver rodando localmente)
REDIS_HOST=localhost

# Porta do seu contêiner Redis (padrão do comando Docker acima)
REDIS_PORT=6379
```

## ▶️ Executando o Bot

> **Importante:** Certifique-se de que seu `venv` está ativado (você verá `(venv)` no seu terminal) e que o contêiner do Redis está rodando no Docker.

### 1. Manualmente (via Terminal)

```bash
python main.py
```

### 2. Automatizado (Script .bat no Windows)

Crie um arquivo `iniciar_bot.bat` com o conteúdo abaixo. Para iniciar o bot, basta dar um duplo clique neste arquivo.

```batchfile
@echo off
title Beatrice Bot

echo Ativando o ambiente virtual...
call venv\Scripts\activate.bat
    
echo Iniciando o bot Beatrice...
python main.py
    
pause
```

## 📂 Estrutura do Projeto

```text
/seu-projeto/
|
+-- venv/               <-- Pasta do ambiente virtual
+-- main.py             <-- O código principal do bot
+-- iniciar_bot.bat     <-- Script de inicialização (Opcional)
+-- requirements.txt    <-- Lista de dependências Python
+-- .env                <-- Arquivo de segredos (NÃO ENVIE PARA O GITHUB!)
+-- README.md           <-- Este arquivo
```
