# Agenda PY

## Como rodar

    python main.py

## Arquivos

| Arquivo | O que tem |
|---|---|
| `contatos.py` | Funções das operações da agenda (`cadastrar`, `listar`, `buscar`, `editar` e `excluir`), sem `input`, além dos testes no bloco principal. |
| `main.py` | Menu de terminal, leitura de entradas do usuário e chamadas para as funções de `contatos.py`. |

## O que ele faz

Cadastra contatos (recusando nome vazio ou repetido sem diferenciar maiúsculas e minúsculas), lista em ordem alfabética e numerados, busca por parte do nome, edita telefone e/ou e-mail mantendo valores antigos ao pressionar Enter e exclui contatos pelo nome.

## Limitação conhecida

Os contatos ficam apenas na memória durante a execução do programa e são perdidos ao fechar.
