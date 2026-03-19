import os
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN não configurado")

if not TELEGRAM_CHAT_ID:
    raise ValueError("TELEGRAM_CHAT_ID não configurado")

if not NEWS_API_KEY:
    raise ValueError("NEWS_API_KEY não configurado")

URL_NEWS_API="https://newsapi.org/v2/everything"

IDIOMA="pt"
MAX_NOTICIAS=30
CATEGORIA_PADRAO = "tecnologia"
HORARIOS = {
    "tecnologia": "21:56",
    "economia": "21:57",
    "politica": "21:58"
}
CATEGORIAS = {

    "tecnologia": {
        "palavras_chave": "tecnologia OR inteligência artificial OR robótica OR computação quântica OR pesquisa científica OR chip OR semicondutor",
        "dominios": "tecmundo.com.br,olhardigital.com.br,canaltech.com.br,techtudo.com.br,tecnoblog.net,inovacaotecnologica.com.br",
        "palavras_proibidas": [
            "oferta",
            "promoção",
            "review",
            "desconto",
            "ofertas do dia",
            "mês do consumidor",
            "smartphone em oferta",
            "monitor em oferta",
            "tablet em oferta"
        ],
        "palavras_relevantes": [
            "ia",
            "inteligência artificial",
            "robótica",
            "cientistas",
            "pesquisa",
            "descoberta",
            "nasa",
            "espaço",
            "satélite",
            "chip",
            "semicondutor",
            "computação quântica",
            "algoritmo",
            "modelo",
            "energia",
            "bateria"
        ]
    },

    "economia": {
        "palavras_chave": "economia OR mercado financeiro OR bolsa OR investimentos",
        "dominios": "infomoney.com.br,valor.globo.com,moneytimes.com.br,forbes.com.br",
        "palavras_proibidas": [
            "curso",
            "ebook",
            "aprenda",
            "guia completo",
            "como ficar rico",
            "segredo",
            "passo a passo"
        ],
        "palavras_relevantes": [
            "economia",
            "inflação",
            "juros",
            "taxa selic",
            "banco central",
            "mercado financeiro",
            "bolsa",
            "ações",
            "investimentos",
            "ibovespa",
            "dólar",
            "câmbio",
            "crescimento",
            "recessão",
            "pib"
        ]
    },

    "politica": {
        "palavras_chave": "politica OR política OR governo OR congresso OR STF OR TSE OR eleições OR estado OR democracia",
        "dominios": "",
        "palavras_proibidas": [
            "blog"
        ],
        "palavras_relevantes": [
            "governo",
            "congresso",
            "senado",
            "câmara",
            "deputados",
            "presidente",
            "ministro",
            "eleições",
            "reforma",
            "política",
            "votação",
            "projeto de lei",
            "supremo",
            "stf",
            "tse",
            "tcu",
            "judiciário",
            "pec",
            "emenda",
            "justiça",
            "tributária",
            "previdência",
            "cpi",
            "cpmi",
            "vereador",
            "corrupção",
            "político",
            "inquérito",
            "juiz",
            "alínea",
            "inciso",
            "comissão",
            "guerra",
            "lula",
            "bolsonaro",
            "planalto",
            "câmara",
            "deputado",
            "senador",
            "governador",
            "prefeito",
            "itamaraty",
            "brasileiros",
            "facção",
            "constituição",
            "parlamento",
            "parlamentar",
            "estatal",
            "presidencialismo",
            "estadista",
            "democracia",
            "ideologia",
            "instituição",
            "instituições",
            "parlamento",
            "reunião",
            "reuniões",
            "debate",
            "discurso",
            "narrativa",
            "demagogia",
            "partido",
            "decisão",
            "soberania"
        ]
    }

}