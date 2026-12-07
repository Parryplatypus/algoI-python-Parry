def _pegar_nome(contato):
    return contato["nome"].lower()


def cadastrar(agenda, nome, telefone, email=""):
    nome_limpo = nome.strip()
    if not nome_limpo:
        return False, "O nome não pode ficar vazio."

    for c in agenda:
        if c["nome"].lower() == nome_limpo.lower():
            return False, f"Já existe um contato chamado {nome_limpo}."

    agenda.append({
        "nome": nome_limpo,
        "telefone": telefone.strip(),
        "email": email.strip(),
    })
    return True, f"{nome_limpo} cadastrado(a)!"


def listar(agenda):
    return sorted(agenda, key=_pegar_nome)


def buscar(agenda, termo):
    termo_limpo = termo.strip().lower()
    if not termo_limpo:
        return []
    return [c for c in listar(agenda) if termo_limpo in c["nome"].lower()]


def editar(agenda, nome, **kwargs):
    nome_limpo = nome.strip().lower()
    for c in agenda:
        if c["nome"].lower() == nome_limpo:
            novo_tel = kwargs.get("telefone", "").strip()
            novo_email = kwargs.get("email", "").strip()
            if novo_tel:
                c["telefone"] = novo_tel
            if novo_email:
                c["email"] = novo_email
            return True, f"Contato {c['nome']} atualizado!"
    return False, f"Contato '{nome}' não encontrado."


def excluir(agenda, nome):
    nome_limpo = nome.strip().lower()
    for i, c in enumerate(agenda):
        if c["nome"].lower() == nome_limpo:
            removido = agenda.pop(i)
            return True, f"Contato {removido['nome']} excluído."
    return False, f"Contato '{nome}' não encontrado."


if __name__ == "__main__":
    teste_agenda = []
    assert cadastrar(teste_agenda, "Bia", "99999-1111", "bia@email.com")[0] is True
    assert cadastrar(teste_agenda, "bia", "11111-1111")[0] is False
    assert cadastrar(teste_agenda, "   ", "22222-2222")[0] is False
    assert cadastrar(teste_agenda, "Caio", "98888-3333")[0] is True
    assert cadastrar(teste_agenda, "Ana", "97777-4444")[0] is True

    ordenados = listar(teste_agenda)
    assert [c["nome"] for c in ordenados] == ["Ana", "Bia", "Caio"]
    assert len(buscar(teste_agenda, "a")) == 3
    assert [c["nome"] for c in buscar(teste_agenda, "CA")] == ["Caio"]
    assert len(buscar(teste_agenda, "zé")) == 0

    assert editar(teste_agenda, "Ana", telefone="90000-0000", email="")[0] is True
    assert ordenados[0]["telefone"] == "90000-0000"
    assert ordenados[0]["email"] == ""

    assert excluir(teste_agenda, "bia")[0] is True
    assert excluir(teste_agenda, "zé")[0] is False
    print("Todos os testes passaram com sucesso!")
