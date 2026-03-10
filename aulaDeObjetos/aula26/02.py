class pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

   

# 1. Pegando os dados do usuário
nome_digitado = input("Digite o nome: ")
idade_digitada = input("Digite a idade: ")


# 2. Criando o objeto "pessoa1" usando esses dados
pessoa1 = pessoa(nome_digitado, idade_digitada)

#----------------------------------------------------------------
#definindo a classe de produtos
class produtos:
    def __init__ (self, produto, valor):
        self.produto = produto
        self.valor = valor
    
    
#CAPTURANDO NOME DOS PRODUTOS
nomeDoProduto = str(input("qual produto deseja cadastrar? "))

#CAPTURANDO O VALOR DOS PRODUTOS
valorDosProdutos = float(input("qual o valor do produto? "))