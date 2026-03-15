# main.py - Arquivo principal do sistema ERP para Escola Particular
# Este arquivo contém o menu principal e o loop de execução do programa,
# permitindo ao usuário interagir com as funcionalidades do sistema.

# Importa a classe SistemaEscola do módulo sistema_escola, que gerencia todas as operações
from sistema_escola import SistemaEscola

# Cria uma instância da classe SistemaEscola para gerenciar alunos e professores
sistema = SistemaEscola()

# Loop principal do programa: executa indefinidamente até o usuário escolher sair
while True:
    # Exibe o cabeçalho do menu principal
    print("\n===== ERP ESCOLA PARTICULAR =====")
    # Lista as opções disponíveis no menu
    print("1 - Cadastrar aluno")  # Permite adicionar um novo aluno ao sistema
    print("2 - Listar alunos")    # Exibe todos os alunos cadastrados
    print("3 - Editar aluno")     # Permite modificar dados de um aluno existente
    print("4 - Remover aluno")    # Remove um aluno do sistema
    print("5 - Cadastrar professor")  # Adiciona um novo professor
    print("6 - Listar professores")   # Exibe todos os professores cadastrados
    print("7 - Remover professor")    # Remove um professor do sistema
    print("0 - Sair")             # Encerra o programa

    # Solicita ao usuário que escolha uma opção do menu
    opcao = input("Escolha uma opção: ")

    # Estrutura condicional para processar a opção escolhida
    if opcao == "1":
        # Chama o método para cadastrar um novo aluno
        sistema.cadastrar_aluno()

    elif opcao == "2":
        # Chama o método para listar todos os alunos
        sistema.listar_alunos()

    elif opcao == "3":
        # Chama o método para editar dados de um aluno
        sistema.editar_aluno()

    elif opcao == "4":
        # Chama o método para remover um aluno
        sistema.remover_aluno()

    elif opcao == "5":
        # Chama o método para cadastrar um novo professor
        sistema.cadastrar_professor()

    elif opcao == "6":
        # Chama o método para listar todos os professores
        sistema.listar_professores()

    elif opcao == "7":
        # Chama o método para remover um professor
        sistema.remover_professor()

    elif opcao == "0":
        # Exibe mensagem de encerramento e quebra o loop
        print("Encerrando o sistema...")
        break

    else:
        # Trata opções inválidas, informando o usuário
        print("Opção inválida. Tente novamente.")