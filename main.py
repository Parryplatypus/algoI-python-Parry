import armazenamento
import contatos
import entrada


def mostrar(lista):
    if not lista:
        print("Nenhum contato encontrado.")
        return
    for i, c in enumerate(lista, start=1):
        email_txt = f" | {c['email']}" if c["email"] else ""
        print(f"{i}. {c['nome']} | {c['telefone']}{email_txt}")


def main():
    print("=== AGENDA PY ===")
    agenda = armazenamento.carregar()

    while True:
        print("1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair")
        opcao = entrada.ler_opcao()

        if opcao == 1:
            nome = entrada.ler_obrigatorio("Nome: ")
            telefone = entrada.ler_obrigatorio("Telefone: ")
            email = entrada.ler_email("E-mail (Enter pula): ")
            sucesso, msg = contatos.cadastrar(agenda, nome, telefone, email)
            print(msg)
            if sucesso:
                armazenamento.salvar(agenda)

        elif opcao == 2:
            mostrar(contatos.listar(agenda))

        elif opcao == 3:
            termo = input("Buscar por: ")
            mostrar(contatos.buscar(agenda, termo))

        elif opcao == 4:
            nome = entrada.ler_obrigatorio("Nome do contato para editar: ")
            telefone = input("Novo telefone (Enter mantém): ").strip()
            email = entrada.ler_email("Novo e-mail (Enter mantém): ")
            sucesso, msg = contatos.editar(agenda, nome, telefone=telefone, email=email)
            print(msg)
            if sucesso:
                armazenamento.salvar(agenda)

        elif opcao == 5:
            nome = entrada.ler_obrigatorio("Nome do contato para excluir: ")
            sucesso, msg = contatos.excluir(agenda, nome)
            print(msg)
            if sucesso:
                armazenamento.salvar(agenda)

        elif opcao == 0:
            print(f"Até mais! {len(agenda)} contato(s) guardado(s) em {armazenamento.ARQUIVO_CONTATOS}.")
            break


if __name__ == "__main__":
    main()
