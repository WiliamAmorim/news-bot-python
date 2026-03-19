import json
from pathlib import Path

ARQUIVO_HISTORICO = Path("data/noticias_enviadas.json")


def carregar_urls():
    if not ARQUIVO_HISTORICO.exists():
        return set()

    with open(ARQUIVO_HISTORICO, "r", encoding="utf-8") as f:
        data = json.load(f)

    return set(data.get("urls", []))


def salvar_urls(urls):
    data = {"urls": list(urls)}

    with open(ARQUIVO_HISTORICO, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        print("URLs salvas em data/noticias_enviadas.json")