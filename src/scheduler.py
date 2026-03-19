import schedule
import time
from news_processor import executar_categoria
from config import HORARIOS

def job_tecnologia():
    print("\n🧠 TECNOLOGIA")
    executar_categoria("tecnologia")

def job_economia():
    print("\n💰 ECONOMIA")
    executar_categoria("economia")

def job_politica():
    print("\n🏛 POLÍTICA")
    executar_categoria("politica")

def iniciar_agendador():
    for categoria, horario in HORARIOS.items():
        schedule.every().day.at(horario).do(executar_categoria, categoria)

    print("⏰ Agendador iniciado...\n")
    for categoria, horario in HORARIOS.items():
        print(f"{horario} → {categoria}")

    while True:
        schedule.run_pending()
        time.sleep(30)