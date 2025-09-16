# Estruturas principais
pacientes = []  # Lista de pacientes cadastrados
fila_vacinacao = []  # Fila de espera para vacinação
historico_vacinados = []  # Pilha de pacientes vacinados


def menu():
    print("\n===== Clínica de Vacinas =====")
    print("1 - Cadastrar paciente")
    print("2 - Adicionar paciente na fila de vacinação")
    print("3 - Chamar próximo paciente para vacinação")
    print("4 - Ver fila de espera")
    print("5 - Ver histórico de pacientes vacinados")
    print("6 - Buscar paciente cadastrado")
    print("7 - Listar pacientes cadastrados ordenados")
    print("8 - Listar pacientes apenas cadastrados")
    print("9 - Ajustar informações de um paciente")
    print("10 - Sair")


def cadastrar_paciente():
    nome = input("Digite o nome do paciente: ").strip()
    if nome == "":
        print("Nome não pode estar em branco.")
        return

    try:
        codigo = int(input("Digite o código do paciente: "))
    except ValueError:
        print("Código inválido. Deve ser um número inteiro.")
        return

    for paciente in pacientes:
        if paciente[1] == codigo:
            print("Código já cadastrado. Escolha outro.")
            return

    paciente = [nome, codigo]
    pacientes.append(paciente)
    print(f"Paciente {nome}, código {codigo}, cadastrado com sucesso!")


def buscar_paciente(codigo):
    for paciente in pacientes:
        if paciente[1] == codigo:
            return paciente
    return None


def adicionar_na_fila():
    try:
        codigo = int(input("Digite o código do paciente para adicionar na fila de vacinação: "))
    except ValueError:
        print("Código inválido. Deve ser um número inteiro.")
        return

    paciente = buscar_paciente(codigo)
    if paciente:
        fila_vacinacao.append(paciente)
        print(f"Paciente {paciente[0]} adicionado na fila de vacinação.")
    else:
        print("Paciente não encontrado no cadastro.")


def chamar_proximo():
    if len(fila_vacinacao) > 0:
        paciente = fila_vacinacao.pop(0)
        historico_vacinados.append(paciente)
        print(f"Chamando paciente para vacinação: {paciente[0]}")
    else:
        print("Fila de vacinação vazia.")


def ver_fila():
    if len(fila_vacinacao) == 0:
        print("Fila de vacinação vazia.")
    else:
        print("Fila de vacinação:")
        for paciente in fila_vacinacao:
            print(f"- {paciente[0]} (Código: {paciente[1]})")


def ver_historico():
    if len(historico_vacinados) == 0:
        print("Histórico vazio.")
    else:
        print("Histórico de pacientes vacinados:")
        for paciente in reversed(historico_vacinados):
            print(f"- {paciente[0]} (Código: {paciente[1]})")


def buscar_paciente_cadastro():
    try:
        codigo = int(input("Digite o código do paciente que deseja buscar: "))
    except ValueError:
        print("Código inválido. Deve ser um número inteiro.")
        return

    paciente = buscar_paciente(codigo)
    if paciente:
        print(f"Paciente encontrado: {paciente[0]} (Código: {paciente[1]})")
    else:
        print("Paciente não encontrado no cadastro.")


def listar_pacientes_ordenados():
    if len(pacientes) == 0:
        print("Nenhum paciente cadastrado.")
        return

    criterio = input("Ordenar por (1) Nome ou (2) Código? ").strip()
    lista_ordenada = pacientes.copy()

# ordenação usando Selection Sort
    for i in range(len(lista_ordenada)):
        min_idx = i
        for j in range(i + 1, len(lista_ordenada)):
            if criterio == '1':
                if lista_ordenada[j][0].lower() < lista_ordenada[min_idx][0].lower():
                    min_idx = j
            elif criterio == '2':
                if lista_ordenada[j][1] < lista_ordenada[min_idx][1]:
                    min_idx = j
        lista_ordenada[i], lista_ordenada[min_idx] = lista_ordenada[min_idx], lista_ordenada[i]

    print("\nPacientes cadastrados ordenados:")
    for paciente in lista_ordenada:
        print(f"- {paciente[0]} (Código: {paciente[1]})")


def listar_pacientes_apenas_cadastrados():
    apenas_cadastrados = []
    for paciente in pacientes:
        if paciente not in fila_vacinacao and paciente not in historico_vacinados:
            apenas_cadastrados.append(paciente)

    if len(apenas_cadastrados) == 0:
        print("Todos os pacientes cadastrados já estão na fila ou foram vacinados.")
    else:
        print("Pacientes cadastrados que ainda não foram para a fila nem vacinados:")
        for paciente in apenas_cadastrados:
            print(f"- {paciente[0]} (Código: {paciente[1]})")



def ajustar_dados_paciente():
    try:
        codigo = int(input("Digite o código do paciente que deseja alterar: "))
    except ValueError:
        print("Código inválido.")
        return

    paciente = buscar_paciente(codigo)
    if paciente:
        print(f"Paciente encontrado: {paciente[0]} (Código: {paciente[1]})")
        novo_nome = input("Digite o novo nome (ou pressione Enter para manter): ").strip()
        try:
            novo_codigo = input("Digite o novo código (ou pressione Enter para manter): ").strip()
            if novo_codigo:
                novo_codigo = int(novo_codigo)
        except ValueError:
            print("Código inválido.")
            return

        # Atualizar nome
        if novo_nome:
            paciente[0] = novo_nome

        # Atualizar código (verifica duplicidade)
        if novo_codigo:
            for p in pacientes:
                if p[1] == novo_codigo and p != paciente:
                    print("Já existe outro paciente com esse código.")
                    return
            paciente[1] = novo_codigo

        print("Dados do paciente atualizados com sucesso.")
    else:
        print("Paciente não encontrado.")


# Laço principal
if __name__ == '__main__':
    while True:
        menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == '1':
            cadastrar_paciente()
        elif opcao == '2':
            adicionar_na_fila()
        elif opcao == '3':
            chamar_proximo()
        elif opcao == '4':
            ver_fila()
        elif opcao == '5':
            ver_historico()
        elif opcao == '6':
            buscar_paciente_cadastro()
        elif opcao == '7':
            listar_pacientes_ordenados()
        elif opcao == '8':
            listar_pacientes_apenas_cadastrados()
        elif opcao == '9':
            ajustar_dados_paciente()
        elif opcao == '10':
            print("Saindo... Obrigado por usar nosso sistema!")
            break
        else:
            print("Opção inválida. Escolha outra opção.")
