# 🧠 News Bot — Automação de Notícias com Python

Um bot automatizado que coleta, filtra e envia notícias relevantes diretamente para o Telegram, com base em critérios personalizados.

---

## 🚀 Funcionalidades

* 📡 Coleta automática de notícias via API
* 🧠 Filtro por relevância (palavras-chave)
* 🚫 Remoção de conteúdos indesejados
* 🔁 Evita envio de notícias duplicadas
* ⏰ Execução agendada por categoria
* 📊 Logs detalhados por execução
* 📲 Envio formatado para Telegram

---

## 🎥 Demonstração

![Demonstração do Bot](Video2.gif)

<!-- Opcional: GitHub não reproduz vídeo diretamente -->

<!--
<video src="Video2.mp4" controls width="600"></video>
-->

---

## 🏗 Arquitetura do Projeto

```
news_bot/
│
├── src/
│   ├── news_processor.py
│   ├── config.py
│   ├── history.py
│   ├── logger.py
│   ├── run_bot.py
│   ├── schedule.py
│   │
│   ├── api/
│   │   ├── news_client.py
│   │   └── telegram_client.py
│   │
│   └── models/
│       └── news_article.py
│
├── data/
├── logs/
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

---

## ⚙️ Tecnologias utilizadas

* Python 3.10+
* requests
* schedule
* python-dotenv

---

## 🔧 Configuração do ambiente

### 1️⃣ Clone o repositório

```bash
git clone https://github.com/seu-usuario/news_bot.git
cd news_bot
```

---

### 2️⃣ Crie um ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Instale as dependências

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure o arquivo `.env`

Crie um arquivo `.env` na raiz do projeto:

```
NEWS_API_KEY=your_api_key
TELEGRAM_BOT_TOKEN=your_token
TELEGRAM_CHAT_ID=your_chat_id
```

---

## ▶️ Como executar

```bash
python src/run_bot.py
```

O bot iniciará o agendador e executará automaticamente as categorias definidas.

---

## 🧠 Lógica de funcionamento

1. Coleta notícias da API
2. Filtra por:

   * palavras proibidas
   * palavras relevantes
   * score mínimo
3. Remove notícias já enviadas
4. Ordena por relevância
5. Limita a 5 notícias por categoria
6. Envia para o Telegram
7. Registra logs da execução

---

## 📊 Logs

Os logs são gerados automaticamente na pasta:

```
logs/
```

Incluem:

* início da execução
* categorias processadas
* notícias descartadas
* erros
* envios realizados

---

## 📁 Persistência de dados

As URLs já enviadas são armazenadas em:

```
data/noticias_enviadas.json
```

---

## 🔒 Segurança

* Dados sensíveis são armazenados no `.env`
* `.env` não é versionado (via `.gitignore`)

---

## 💡 Melhorias futuras

* Integração com banco de dados
* Dashboard web
* Classificação com IA
* Suporte a múltiplos usuários
* Deploy em nuvem (AWS / Railway)

---

## 🤝 Contribuição

Sinta-se à vontade para contribuir ou sugerir melhorias!

---

## 📌 Autor

Projeto desenvolvido Wiliam
