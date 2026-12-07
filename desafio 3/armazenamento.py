import json
from pathlib import Path

PASTA_DADOS = Path("dados")
ARQUIVO_CONTATOS = PASTA_DADOS / "contatos.json"
ARQUIVO_BACKUP = PASTA_DADOS / "contatos_backup.json"


def _ler_json_valido(caminho):
    with caminho.open("r", encoding="utf-8") as f:
        dados = json.load(f)
    if not isinstance(dados, list):
        raise ValueError("Formato inválido: esperado uma lista.")
    return dados


def carregar():
    if not ARQUIVO_CONTATOS.exists():
        if ARQUIVO_BACKUP.exists():
            try:
                agenda = _ler_json_valido(ARQUIVO_BACKUP)
                print(f"Atenção: {ARQUIVO_CONTATOS} não encontrado.")
                print(f"Recuperei {len(agenda)} contato(s) do backup.")
                return agenda
            except (json.JSONDecodeError, ValueError, OSError):
                print(f"Atenção: o backup {ARQUIVO_BACKUP} também está estragado.")
                print("Começando com a agenda vazia.")
                return []
        print("Nenhum contato salvo ainda. Começando com a agenda vazia.")
        return []

    try:
        agenda = _ler_json_valido(ARQUIVO_CONTATOS)
        print(f"{len(agenda)} contato(s) carregado(s) de {ARQUIVO_CONTATOS}.")
        return agenda
    except (json.JSONDecodeError, ValueError, OSError):
        print(f"Atenção: {ARQUIVO_CONTATOS} está estragado.")
        if ARQUIVO_BACKUP.exists():
            try:
                agenda = _ler_json_valido(ARQUIVO_BACKUP)
                print(f"Recuperei {len(agenda)} contato(s) do backup.")
                return agenda
            except (json.JSONDecodeError, ValueError, OSError):
                print(f"Atenção: {ARQUIVO_BACKUP} também está estragado.")
        print("Começando com a agenda vazia.")
        return []


def salvar(agenda):
    PASTA_DADOS.mkdir(exist_ok=True)

    if ARQUIVO_CONTATOS.exists():
        try:
            _ler_json_valido(ARQUIVO_CONTATOS)
            conteudo_atual = ARQUIVO_CONTATOS.read_text(encoding="utf-8")
            ARQUIVO_BACKUP.write_text(conteudo_atual, encoding="utf-8")
        except (json.JSONDecodeError, ValueError, OSError):
            pass

    with ARQUIVO_CONTATOS.open("w", encoding="utf-8") as f:
        json.dump(agenda, f, ensure_ascii=False, indent=2)
    print("(salvo)")
