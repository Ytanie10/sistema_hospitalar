pacientes = []

historico = []

contador_id = 1


def validar_contacto():

    while True:

        contacto = input("Contacto (9 dígitos): ").strip()

        if contacto.isdigit() and len(contacto) == 9:
            return contacto

        print("Erro! O contacto deve ter 9 dígitos.")


def validar_cidade():

    while True:

        cidade = input("Cidade: ").strip()

        if cidade.replace(" ", "").isalpha():
            return cidade

        print("Erro! A cidade deve conter apenas letras.")


def validar_gravidade():

    while True:

        gravidade = input("Gravidade (1-5): ")

        if gravidade.isdigit():

            gravidade = int(gravidade)

            if 1 <= gravidade <= 5:
                return gravidade

        print("Erro! Digite um número entre 1 e 5.")


def registar_paciente():

    global contador_id

    print("\n--- REGISTAR PACIENTE ---")

    nome = input("Nome: ").strip()

    contacto = validar_contacto()

    cidade = validar_cidade()

    rua = input("Rua: ").strip()

    numero_casa = input("Número da casa: ").strip()

    gravidade = validar_gravidade()

    id_paciente = contador_id

    senha = "A" + str(contador_id).zfill(3)

    paciente = {
        "id": id_paciente,
        "senha": senha,
        "nome": nome,
        "contacto": contacto,
        "cidade": cidade,
        "rua": rua,
        "numero_casa": numero_casa,
        "gravidade": gravidade
    }

    pacientes.append(paciente)

    contador_id += 1

    print("\nPaciente registado com sucesso!")
    print("ID:", id_paciente)
    print("Senha:", senha)


def atender_paciente():

    if not pacientes:
        print("\nNão existem pacientes em espera.")
        return

    paciente_prioritario = max(
        pacientes,
        key=lambda p: p["gravidade"]
    )

    pacientes.remove(paciente_prioritario)

    historico.append(paciente_prioritario)

    print("\n--- PACIENTE CHAMADO ---")
    print("Nome:", paciente_prioritario["nome"])
    print("Senha:", paciente_prioritario["senha"])
    print("Gravidade:", paciente_prioritario["gravidade"])


def mostrar_pacientes():

    if not pacientes:
        print("\nNão existem pacientes.")
        return

    print("\n--- PACIENTES EM ESPERA ---")

    for p in pacientes:

        print("-------------------")
        print("ID:", p["id"])
        print("Senha:", p["senha"])
        print("Nome:", p["nome"])
        print("Contacto:", p["contacto"])
        print("Cidade:", p["cidade"])
        print("Rua:", p["rua"])
        print("Número:", p["numero_casa"])
        print("Gravidade:", p["gravidade"])


def mostrar_historico():

    if not historico:
        print("\nHistórico vazio.")
        return

    print("\n--- HISTÓRICO DE PACIENTES ---")

    for p in historico:

        print("-------------------")
        print("Nome:", p["nome"])
        print("Senha:", p["senha"])
        print("Gravidade:", p["gravidade"])


def remover_paciente():

    if not pacientes:
        print("\nNão existem pacientes.")
        return

    try:

        id_remover = int(input("Digite o ID do paciente: "))

        for p in pacientes:

            if p["id"] == id_remover:

                pacientes.remove(p)

                print("Paciente removido com sucesso.")
                return

        print("Paciente não encontrado.")

    except ValueError:
        print("Erro! Digite um número válido.")


while True:

    print("\n======================")
    print(" SISTEMA HOSPITALAR ")
    print("======================")

    print("1. Registar paciente")
    print("2. Atender paciente")
    print("3. Mostrar pacientes")
    print("4. Mostrar histórico")
    print("5. Remover paciente")
    print("6. Sair")

    op = input("Escolha uma opção: ")

    if op == "1":
        registar_paciente()

    elif op == "2":
        atender_paciente()

    elif op == "3":
        mostrar_pacientes()

    elif op == "4":
        mostrar_historico()

    elif op == "5":
        remover_paciente()

    elif op == "6":
        print("\nPrograma terminado.")
        break

    else:
        print("Opção inválida.")