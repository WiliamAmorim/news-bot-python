import requests
from config import NEWS_API_KEY, MAX_NOTICIAS, IDIOMA, CATEGORIAS, CATEGORIA_PADRAO
from config import URL_NEWS_API

def get_top_headlines(categoria=CATEGORIA_PADRAO):

    config_categoria = CATEGORIAS[categoria]

    params = {
        "apiKey": NEWS_API_KEY,
        "q": config_categoria["palavras_chave"],
        "domains": config_categoria["dominios"],
        "language": IDIOMA,
        "sortBy": "publishedAt",
        "pageSize": MAX_NOTICIAS
    }

    response = requests.get(URL_NEWS_API, params=params)

    return response.json()