# aluno.py - Módulo responsável por definir a classe Aluno
# Este arquivo contém a implementação da classe Aluno, que representa um estudante no sistema escolar
# Utiliza conceitos de Programação Orientada a Objetos (POO) como encapsulamento, getters e setters

# Classe que representa a entidade Aluno dentro do sistema
# Cada objeto criado dessa classe será um aluno cadastrado no ERP (Sistema de Gestão Escolar)
# A classe utiliza encapsulamento para proteger os dados dos alunos

class Aluno:

    # Método construtor (__init__)
    # É executado automaticamente quando um novo objeto Aluno é criado
    # Recebe os parâmetros necessários para inicializar um aluno
    # Parâmetros:
    # - id_aluno: Identificador único do aluno (inteiro)
    # - nome: Nome completo do aluno (string)
    # - idade: Idade do aluno em anos (inteiro)
    # - serie: Série ou ano escolar do aluno (string, ex: "1º ano")
    def __init__(self, id_aluno, nome, idade, serie):

        # Atributos privados (encapsulamento)
        # O prefixo "__" indica que o atributo é privado e não deve ser acessado diretamente fora da classe
        # Isso protege os dados de modificações acidentais e permite controle sobre como os dados são alterados
        self.__id_aluno = id_aluno  # Armazena o ID único do aluno
        self.__nome = nome  # Armazena o nome do aluno
        self.__idade = idade  # Armazena a idade do aluno
        self.__serie = serie  # Armazena a série escolar do aluno


    # Métodos GET (Getters) - servem para acessar os valores dos atributos privados
    # Esses métodos permitem leitura dos dados sem permitir modificação direta
    # Retornam o valor do atributo correspondente

    # Getter para o ID do aluno
    # Retorna: int - o ID do aluno
    def get_id(self):
        return self.__id_aluno

    # Getter para o nome do aluno
    # Retorna: str - o nome do aluno
    def get_nome(self):
        return self.__nome

    # Getter para a idade do aluno
    # Retorna: int - a idade do aluno
    def get_idade(self):
        return self.__idade

    # Getter para a série do aluno
    # Retorna: str - a série escolar do aluno
    def get_serie(self):
        return self.__serie


    # Métodos SET (Setters) - servem para alterar os valores dos atributos privados
    # Esses métodos permitem modificação controlada dos dados
    # Recebem um novo valor e atualizam o atributo correspondente
    # Não retornam valor (void)

    # Setter para o nome do aluno
    # Parâmetro: nome (str) - o novo nome do aluno
    def set_nome(self, nome):
        self.__nome = nome

    # Setter para a idade do aluno
    # Parâmetro: idade (int) - a nova idade do aluno
    def set_idade(self, idade):
        self.__idade = idade

    # Setter para a série do aluno
    # Parâmetro: serie (str) - a nova série do aluno
    def set_serie(self, serie):
        self.__serie = serie


    # Método responsável por exibir os dados do aluno na tela
    # Utilizado quando listamos os alunos cadastrados no sistema
    # Imprime uma formatação organizada dos dados do aluno
    # Não recebe parâmetros e não retorna valor
    def exibir_dados(self):

        # Imprime o ID do aluno usando f-string para formatação
        print(f"ID: {self.__id_aluno}")
        # Imprime o nome do aluno
        print(f"Nome: {self.__nome}")
        # Imprime a idade do aluno
        print(f"Idade: {self.__idade}")
        # Imprime a série do aluno
        print(f"Série: {self.__serie}")
        # Imprime uma linha separadora para melhor visualização
        print("----------------------")