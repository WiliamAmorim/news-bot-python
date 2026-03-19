import requests
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
from logger import configurar_logger

logger = configurar_logger()

BASE_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"


def enviar_mensagem(texto: str):

    url = f"{BASE_URL}/sendMessage"

    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": texto,
        "parse_mode": "HTML",
        "disable_web_page_preview": False
    }

    try:

        response = requests.post(url, json=payload, timeout=10)

        if response.status_code != 200:
            logger.error(
                f"Erro ao enviar mensagem Telegram: {response.text}"
            )
        else:
            logger.info("Mensagem enviada ao Telegram")

    except Exception as e:

        logger.exception(
            f"Falha ao enviar mensagem Telegram: {str(e)}"
        )