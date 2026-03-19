from scheduler import iniciar_agendador
from logger import configurar_logger

logger = configurar_logger()

if __name__ == "__main__":
    logger.info(f"===== INICIANDO NOVA EXECUÇÃO DO BOT =====")
    iniciar_agendador()