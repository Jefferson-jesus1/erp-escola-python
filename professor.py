# professor.py - Módulo responsável por definir a classe Professor
# Este arquivo contém a implementação da classe Professor, que representa um docente no sistema escolar
# Utiliza conceitos de POO como encapsulamento, getters e setters, similar à classe Aluno

# Classe que representa a entidade Professor dentro do sistema
# Cada objeto criado dessa classe será um professor cadastrado no sistema escolar
# A classe utiliza encapsulamento para proteger os dados dos professores

class Professor:

    # Método construtor (__init__)
    # É executado automaticamente quando um novo objeto Professor é criado
    # Recebe os parâmetros necessários para inicializar um professor
    # Parâmetros:
    # - id_professor: Identificador único do professor (inteiro)
    # - nome: Nome completo do professor (string)
    # - disciplina: Disciplina que o professor leciona (string)
    def __init__(self, id_professor, nome, disciplina):

        # Atributos privados (encapsulamento)
        # O prefixo "__" indica que o atributo é privado e não deve ser acessado diretamente fora da classe
        # Isso protege os dados de modificações acidentais
        self.__id_professor = id_professor  # Armazena o ID único do professor
        self.__nome = nome  # Armazena o nome do professor
        self.__disciplina = disciplina  # Armazena a disciplina do professor


    # Métodos GET (Getters) - servem para acessar os valores dos atributos privados
    # Permitem leitura dos dados sem modificação direta
    # Retornam o valor do atributo correspondente

    # Getter para o ID do professor
    # Retorna: int - o ID do professor
    def get_id(self):
        return self.__id_professor

    # Getter para o nome do professor
    # Retorna: str - o nome do professor
    def get_nome(self):
        return self.__nome

    # Getter para a disciplina do professor
    # Retorna: str - a disciplina do professor
    def get_disciplina(self):
        return self.__disciplina


    # Métodos SET (Setters) - servem para alterar os valores dos atributos privados
    # Permitem modificação controlada dos dados
    # Recebem um novo valor e atualizam o atributo correspondente

    # Setter para o nome do professor
    # Parâmetro: nome (str) - o novo nome do professor
    def set_nome(self, nome):
        self.__nome = nome

    # Setter para a disciplina do professor
    # Parâmetro: disciplina (str) - a nova disciplina do professor
    def set_disciplina(self, disciplina):
        self.__disciplina = disciplina


    # Método responsável por exibir os dados do professor na tela
    # Utilizado quando listamos os professores cadastrados no sistema
    # Imprime uma formatação organizada dos dados do professor
    # Não recebe parâmetros e não retorna valor
    def exibir_dados(self):

        # Imprime o ID do professor usando f-string para formatação
        print(f"ID: {self.__id_professor}")
        # Imprime o nome do professor
        print(f"Nome: {self.__nome}")
        # Imprime a disciplina do professor
        print(f"Disciplina: {self.__disciplina}")
        # Imprime uma linha separadora para melhor visualização
        print("----------------------")