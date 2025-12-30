import textwrap

def menu():
    menu_text = """\n
    ______________ Menu ______________
    [d]\tDepositar
    [s]\tSacar
    [e]\tExtrato
    [nc]\tNova Conta
    [lc]\tLista Contas
    [nu]\tNovo Usuario
    [lu]\tLista Usuarios
    [q]\tSair
    ==> """

    return input(textwrap.dedent(menu_text))

def depositar(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        # Adicionado \n para organizar o extrato
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print("\n=== Depósito realizado com sucesso! ===")
    else:
        print("\n@@@ Operação falhou! O valor informado é inválido. @@@")
    return saldo, extrato

def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques > limite_saques

    if excedeu_saldo:
        print("\n@@@ Operação falhou! Saldo Insuficiente! @@@")

    elif excedeu_limite:
        print("\n@@@ Operação falhou! O valor do saque excedeu o limite! @@@")

    elif excedeu_saques:
        print("\n@@@ Operação falhou! Número de saques excedeu o limite! @@@")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque:\t\tR$ {valor:.2f}\n"
        numero_saques += 1
        print("\n=== Saque realizado com sucesso! ===")
    else:
        print("\n@@@ Operação falhou! Valor inválido! @@@")

    return saldo, extrato

def exibir_extrato(saldo, /, *, extrato):
    print("\n_______________ EXTRATO _____________")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"Saldo:\t\t\tR$ {saldo:.2f}")
    print("=======================================")

def criar_usuario(usuarios):
    cpf = input("Informe o CPF (somente números): ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n@@@ Já existe usuário com esse CPF! @@@@")
        return

    nome = input("Informe o nome completo: ")
    data_nascimento = input("Informe o data de nascimento (dd-mm-aaa): ")
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/sigla estado)")

    usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})

    print("=== Usuário criado com sucesso! ===")

def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if len(usuarios_filtrados) > 0 else None

def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("Informe o CPF: ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n=== Conta criada com sucesso! ===")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}

    print("\n@@@ Usuário não encontrado, fluxo de criação de conta encerrado.")

def listar_contas(contas):
    for conta in contas:
        linha = f"""\
        Agência:\t{conta["agencia"]}
        Conta:\t{conta["numero_conta"]}
        Titular:\t{conta["usuario"]["nome"]}
    """
    print("=" * 100)
    print(textwrap.dedent(linha))

def listar_usuarios(usuarios):
    for usuario in usuarios:
        linha = f"""\
        Nome:\t{usuario["nome"]}
        Data:\t{usuario["data_nascimento"]}
        CPF:\t{usuario["cpf"]}
    """
        print("=" * 100)
        print(textwrap.dedent(linha))

def main():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"

    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []

    while True:
        # CORREÇÃO: Adicionado os parênteses () para chamar a função
        opcao = menu()

        if opcao == "d":
            valor = float(input("Informe o valor do depósito: "))
            saldo, extrato = depositar(saldo, valor, extrato)

        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))

            saldo, extrato = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=limite,
            )

        elif opcao == "e":
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == "nu":
            criar_usuario(usuarios)

        elif opcao == "nc":
            numero_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)

            if conta:
                contas.append(conta)

        elif opcao == "lc":
                listar_contas(contas)

        elif opcao == "lu":
                listar_usuarios(usuarios)

        elif opcao == "q":
            print("\nSaindo do programa... Até logo!")
            break

        else:
            print("\n@@@ Operação inválida, por favor selecione novamente a operação desejada. @@@")

main()