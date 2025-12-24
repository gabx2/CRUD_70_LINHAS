dicionario = []  # Lista de nomes

def salvar():
    with open("dados.txt", "w", encoding="utf-8") as a:
        for nome in dicionario:
            a.write(nome + "\n")
def carregar():
    dicionario.clear()
    try:
        with open("dados.txt", "r", encoding="utf-8") as a:
            for linha in a:
                dicionario.append(linha.strip())
    except FileNotFoundError:
        print("Arquivo ainda não existe.")

while True:
    op = input(
        "1 = Criar\n"        "2 = Carregar\n"        "3 = Listar\n"        "4 = Atualizar\n"        "5 = Deletar\n"        "0 = Sair\n"      "Escolha: ")

    if op == "1":
        dicionario.append(input("Digite o nome: "))
        salvar()

    elif op == "2": #CARREGAR
        carregar()
        print("Dados carregados com sucesso!")

    elif op == "3":    # 3 - LISTAR
        if not dicionario:
            print("Lista vazia.")
        else:
            print("Nomes cadastrados:")
            print("-" * 30)
            for i, nome in enumerate(dicionario):
                print(f"Nº {i+1}")
                print(f"Nome: {nome}")
                print("-" * 30)

    elif op == "4": #ATUALIZAR NOME
        if not dicionario:
            print("Nenhum nome cadastrado.")
            continue

        for i, nome in enumerate(dicionario, 1):
            print(f"{i} - {nome}")
        i = int(input("Número para atualizar: ")) - 1
        if 0 <= i < len(dicionario):
            dicionario[i] = input("Novo nome: ")
            salvar()
            print("Nome atualizado.")
        else:
            print("Número não localizado.")

    elif op == "5": #DELETAR NOME
        if not dicionario:
            print("Lista vazia.")
        else:
            pos = int(input("Digite o número do nome a deletar: "))
            i = pos - 1  # converte para índice real pois tem "+1" antes
            if 0 <= i < len(dicionario):
                removido = dicionario.pop(i)# reescreve o arquivo txt
                salvar()
                print(f"'{removido}' removido do dicionário e do TXT.")
            else:
                print("Nome não localizado.")

    elif op == "0": # 0 - SAIR
        break