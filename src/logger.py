import logging
from pathlib import Path
from datetime import datetime


LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

MAX_LOGS = 30


def limpar_logs_antigos():

    logs = sorted(LOG_DIR.glob("bot_*.log"), key=lambda x: x.stat().st_mtime)

    if len(logs) > MAX_LOGS:

        logs_para_remover = logs[:-MAX_LOGS]

        for log in logs_para_remover:
            log.unlink()


def configurar_logger():

    limpar_logs_antigos()

    agora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    log_file = LOG_DIR / f"bot_{agora}.log"

    logger = logging.getLogger("news_bot")

    logger.setLevel(logging.INFO)

    # evita duplicação de handlers
    if logger.hasHandlers():
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger