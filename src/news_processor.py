from api.news_client import get_top_headlines
from models.news_article import NewsArticle
from datetime import datetime, timedelta
from config import CATEGORIAS
from datetime import datetime
from history import carregar_urls, salvar_urls
from logger import configurar_logger
from api.telegram_client import enviar_mensagem


logger = configurar_logger()

def is_recent(published_at):

    data_noticia = datetime.strptime(published_at, "%Y-%m-%dT%H:%M:%SZ")

    limite = datetime.utcnow() - timedelta(days=2)
    
    return data_noticia >= limite

def contem_palavra_proibida(texto, palavras_proibidas):
    texto = texto.lower()
    for palavra in palavras_proibidas:
        if palavra.lower() in texto:
            return True
    return False


def contem_palavra_relevante(texto, palavras_relevantes):
    texto = texto.lower()
    for palavra in palavras_relevantes:
        if palavra.lower() in texto:
            return True
    return False


def score_relevancia(texto, palavras_relevantes):

    texto = texto.lower()
    score = 0

    for palavra in palavras_relevantes:
        if palavra in texto:
            score += 1

    return score

def executar_categoria(categoria):
    try:
        logger.info(f"Iniciando categoria: {categoria}")
        data = get_top_headlines(categoria)
        articles = data.get("articles", [])
        noticias = []
        config_categoria = CATEGORIAS[categoria]
        palavras_proibidas = config_categoria["palavras_proibidas"]
        palavras_relevantes = config_categoria["palavras_relevantes"]

        urls_enviadas = carregar_urls()

        for article in articles:
            #titulo = article["title"]
            titulo = article.get("title")
            url = article["url"]

            if not titulo:
                print("***** Descartada (Título vazio)")
                logger.info(f"Descartada (Título vazio) {url}")
                continue

            if url in urls_enviadas:
                print("***** Descartada (já enviada):", titulo)
                logger.info(f"Descartada (já enviada): {url}")
                continue
            descricao = article["description"] or ""
            if titulo is None:
                logger.info(f"Descartada (None)")
                continue
            texto = titulo + " " + descricao
            if contem_palavra_proibida(texto, palavras_proibidas):
                print(palavras_proibidas)
                logger.info(f"Descartada (contém palavras proibidas) {url}")
                continue
            score = score_relevancia(texto, palavras_relevantes)
            if score < 1:
                logger.info(f"Descartada (baixas relevância) {url}")
                continue
            noticia = NewsArticle(
                title=titulo,
                source=article["source"]["name"],
                url=article["url"],
                published_at=article["publishedAt"],
                summary=descricao,
                score=score
            )
            noticias.append(noticia)
    
        noticias.sort(key=lambda x: x.score, reverse=True)
        noticias = noticias[:5]
    
        # salva somente notícias enviadas
        for noticia in noticias:
            urls_enviadas.add(noticia.url)
            logger.info(f"Validada: {noticia.url}")
            
        salvar_urls(urls_enviadas)
    
        exibir_boletim(categoria, noticias)
    except Exception as e:
        logger.exception(
            f"Erro ao processar categoria {categoria}: {str(e)}"
        )


def exibir_boletim(categoria, noticias):
    data = datetime.now().strftime("%d/%m/%Y")

    categ = categoria.lower()
    if "economia" in categ or "eco" in categ:
        icone = "💰"
    elif "tecnologia" in categ or "tec" in categ:
        icone = "🧠"
    elif "politica" in categ or "pol" in categ:
        icone = "🏛"
    else:
        icone = "🔵"

    mensagem = f"\n{icone} {categoria.upper()} — {data}\n\n"
    for i, n in enumerate(noticias, start=1):
        mensagem += f"{i}️⃣ {n.title}\n"
        mensagem += f"{n.summary}\n"
        mensagem += f"🔗 {n.url}\n\n"

    # exibe no terminal
    print(mensagem)

    # envia para Telegram
    enviar_mensagem(mensagem)

if __name__ == "__main__":
    news_processor()
