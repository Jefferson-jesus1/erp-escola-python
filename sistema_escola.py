# Importação das classes criadas nos outros arquivos
from aluno import Aluno
from professor import Professor


# Classe principal do sistema
# Responsável por gerenciar alunos e professores
class SistemaEscola:

    # Construtor da classe
    def __init__(self):

        # Listas que armazenam os objetos criados
        # Neste primeiro momento os dados ficam apenas em memória
        self.alunos = []
        self.professores = []


    # ------------------------------------------------
    # CRUD DE ALUNOS
    # ------------------------------------------------

    # CREATE - Cadastrar aluno
    def cadastrar_aluno(self):

        print("\n=== Cadastro de Aluno ===")

        # Coleta de dados digitados pelo usuário
        id_aluno = input("ID do aluno: ")
        nome = input("Nome: ")
        idade = input("Idade: ")
        serie = input("Série: ")

        # Criação do objeto aluno
        aluno = Aluno(id_aluno, nome, idade, serie)

        # Adiciona o aluno na lista
        self.alunos.append(aluno)

        print("Aluno cadastrado com sucesso!")


    # READ - Listar alunos
    def listar_alunos(self):

        print("\n=== Lista de Alunos ===")

        # Verifica se existe aluno cadastrado
        if len(self.alunos) == 0:
            print("Nenhum aluno cadastrado.")
            return

        # Percorre a lista e mostra os dados
        for aluno in self.alunos:
            aluno.exibir_dados()


    # UPDATE - Editar aluno
    def editar_aluno(self):

        print("\n=== Editar Aluno ===")

        id_aluno = input("Digite o ID do aluno: ")

        # Procura o aluno na lista
        for aluno in self.alunos:

            if aluno.get_id() == id_aluno:

                # Solicita novos dados
                novo_nome = input("Novo nome: ")
                nova_idade = input("Nova idade: ")
                nova_serie = input("Nova série: ")

                # Atualiza os dados usando métodos SET
                aluno.set_nome(novo_nome)
                aluno.set_idade(nova_idade)
                aluno.set_serie(nova_serie)

                print("Aluno atualizado com sucesso!")
                return

        # Caso o aluno não seja encontrado
        print("Aluno não encontrado.")


    # DELETE - Remover aluno
    def remover_aluno(self):

        print("\n=== Remover Aluno ===")

        id_aluno = input("Digite o ID do aluno: ")

        for aluno in self.alunos:

            if aluno.get_id() == id_aluno:

                # Remove o objeto da lista
                self.alunos.remove(aluno)

                print("Aluno removido com sucesso!")
                return

        print("Aluno não encontrado.")


    # ------------------------------------------------
    # CRUD DE PROFESSORES
    # ------------------------------------------------

    # CREATE - Cadastrar professor
    def cadastrar_professor(self):

        print("\n=== Cadastro de Professor ===")

        id_prof = input("ID do professor: ")
        nome = input("Nome: ")
        disciplina = input("Disciplina: ")

        professor = Professor(id_prof, nome, disciplina)

        self.professores.append(professor)

        print("Professor cadastrado com sucesso!")


    # READ - Listar professores
    def listar_professores(self):

        print("\n=== Lista de Professores ===")

        if len(self.professores) == 0:
            print("Nenhum professor cadastrado.")
            return

        for professor in self.professores:
            professor.exibir_dados()


    # DELETE - Remover professor
    def remover_professor(self):

        print("\n=== Remover Professor ===")

        id_prof = input("Digite o ID do professor: ")

        for professor in self.professores:

            if professor.get_id() == id_prof:

                self.professores.remove(professor)

                print("Professor removido com sucesso!")
                return

        print("Professor não encontrado.")