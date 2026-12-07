# Agenda PY — agora com memória

## Como rodar

    python main.py

## Arquivos

| Arquivo | O que tem |
|---|---|
| `main.py` | Loop principal do menu, exibição de contatos e integração entre validação, regras e salvamento. |
| `contatos.py` | Funções das operações da agenda mantidas do Desafio 2 sem alterações. |
| `armazenamento.py` | Carregamento e salvamento em `dados/contatos.json` com UTF-8, criação de `dados/contatos_backup.json` e recuperação de backup. |
| `entrada.py` | Leituras validadas para opção do menu (0 a 5), campos obrigatórios e e-mail com `@`. |

## Como os erros são tratados

| Situação | O que acontece |
|---|---|
| Arquivo `dados/contatos.json` não existe | Avisa que não há contatos salvos e começa com a agenda vazia (ou recupera do backup se existir). |
| `dados/contatos.json` estragado ou inválido | Avisa que o arquivo está estragado e recupera os contatos de `dados/contatos_backup.json`. |
| `dados/contatos.json` e `dados/contatos_backup.json` estragados | Avisa sobre a falha e inicia com a agenda vazia sem exibir traceback. |
| Opção do menu não inteira ou fora de 0 a 5 | Exibe mensagem de erro e pergunta novamente até receber uma opção válida. |
| Nome ou telefone vazio ou só espaços | Avisa que o campo não pode ficar vazio e repete a pergunta. |
| E-mail preenchido sem `@` | Informa que o e-mail é inválido e pede novamente (ou aceita vazio ao apertar Enter). |

## Como testar a recuperação

1. Rode `python main.py` e cadastre um contato (ex.: `Ana`).
2. Cadastre outro contato (ex.: `Bia`) para que `dados/contatos_backup.json` fique com `Ana` e `dados/contatos.json` fique com `Ana` e `Bia`.
3. Abra `dados/contatos.json` e substitua o conteúdo por `quebrado`, salvando o arquivo.
4. Rode `python main.py` novamente e confira o aviso de arquivo estragado seguido da recuperação de `Ana` pelo backup.
5. Para testar ambos estragados, escreva `quebrado` também em `dados/contatos_backup.json` e rode `python main.py` para ver o início com agenda vazia sem traceback.
