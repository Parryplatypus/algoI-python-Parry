def ler_opcao():
    while True:
        texto = input("Opção: ").strip()
        try:
            opcao = int(texto)
            if 0 <= opcao <= 5:
                return opcao
            print("Opção fora do intervalo (0 a 5). Tente de novo.")
        except ValueError:
            print("Isso não é um número inteiro. Tente de novo.")


def ler_obrigatorio(prompt):
    while True:
        valor = input(prompt).strip()
        if valor:
            return valor
        print("Este campo não pode ficar vazio. Tente de novo.")


def ler_email(prompt="E-mail (Enter pula): ", permitir_vazio=True):
    while True:
        valor = input(prompt).strip()
        if not valor and permitir_vazio:
            return ""
        if "@" in valor:
            return valor
        print("E-mail inválido: falta o @.")
