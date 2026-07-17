tarefas = []

menu = (
    "1 - Listar tarefas\n"
    "2 - Adicionar tarefa\n"
    "3 - Remover tarefa\n"
    "4 - Sair"
)

while True:
    print(menu)

    escolha = input("Digite uma opção: ")

    match escolha:
        case "1":
            if len(tarefas) == 0:
                print("Tarefa inexistente!")
            else:
                print(tarefas)
        case "2":
            new = input("Digite a tarefa que deseja adicionar: ")
            tarefas.append(new)
            print("Tarefa adicionada com sucesso!")
        case "3":
            print(tarefas)
            escolha_remover = input("Qual tarefa deseja remover?")
            if escolha_remover in tarefas:
                tarefas.remove(escolha_remover)
                print("Tarefa removida com sucesso!")
            else:
                print("Tarefa inexistente!")
        case "4":
            print("Até logo!")
            break
        case _:
            print("Opção inválida")