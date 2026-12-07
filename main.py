import contatos


def mostrar(lista):
    if not lista:
        print("Nenhum contato encontrado.")
        return
    for i, c in enumerate(lista, start=1):
        email_txt = f" | {c['email']}" if c["email"] else ""
        print(f"{i}. {c['nome']} | {c['telefone']}{email_txt}")


def main():
    agenda = []
    print("=== AGENDA PY ===")

    while True:
        print("1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            nome = input("Nome: ")
            telefone = input("Telefone: ")
            email = input("E-mail (Enter pula): ")
            _, msg = contatos.cadastrar(agenda, nome, telefone, email)
            print(msg)

        elif opcao == "2":
            mostrar(contatos.listar(agenda))

        elif opcao == "3":
            termo = input("Buscar por: ")
            mostrar(contatos.buscar(agenda, termo))

        elif opcao == "4":
            nome = input("Nome do contato para editar: ")
            telefone = input("Novo telefone (Enter mantém): ")
            email = input("Novo e-mail (Enter mantém): ")
            _, msg = contatos.editar(agenda, nome, telefone=telefone, email=email)
            print(msg)

        elif opcao == "5":
            nome = input("Nome do contato para excluir: ")
            _, msg = contatos.excluir(agenda, nome)
            print(msg)

        elif opcao == "0":
            print(f"Até mais! {len(agenda)} contato(s) na agenda (e eles somem ao fechar).")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
