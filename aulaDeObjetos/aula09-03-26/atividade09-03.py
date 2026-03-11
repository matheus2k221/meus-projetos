class pessoa:
    def __init__ (self,nome, idade):
        self.nome = nome
        self.idade = idade
        
    #metodo "apresentar"
    def apresentar(self):
        print(f"Óla, seja bem vindo {self.nome} voçê tem {self.idade} anos.")
    



#classes filhas
class Aluno(pessoa): # 1. Aqui você diz: Aluno "é uma" pessoa.
    def __init__(self, nome, idade, curso): # 2. O Aluno recebe 3 coisas.
    
        super().__init__(nome, idade) # 3. A MÁGICA AQUI! ele chama as variaveis nome e idade da classe global chamada pessoa
        
        self.curso = curso
        self.estudar = False
        
    def estudando(self):
        self.estudar = True
        print(f"{self.nome} {self.idade} anos, estudante esta na turma de {self.curso} ")
    
    
class Professor(pessoa):
    def __init__(self, nome, idade, disciplina):
        super().__init__(nome, idade) 
        self.disciplina = disciplina  #disciplina
        
        
    def ensinar(self):
            print(f"professor {self.nome}, {self.idade} anos mestre na materia de {self.disciplina} ") #metodo ensinar 
        
#captura de dados:
"""nome_usuario = ("joao")
idade_usuario = ("29")
curso_usuario = ("programaçao")
prof_disciplina = ("desenvolvimento")"""

#criaçao de objeto
aluno = Aluno("João", 29, "programação")
professor =  Professor("Paulo", 35, "desenvolvimento")



#chamando metodo
aluno.estudando() # Funciona porque é um método do Aluno
professor.ensinar() # Funciona porque é um método do Professor


"""___________________________________________"""
#EXERCÍCIO 2 – Sistema de Veículos#

class Veiculo:
    def __init__ (self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
    def exibir_info(self):
        print(f"{self.marca}, {self.modelo}")

#Crie duas classes filhas:
class Carro(Veiculo):
    def __init__(self, marca, modelo, portas):
        super().__init__(marca, modelo)
        self.portas = portas

    def objeto_carro(self):
        print(f"carro da {self.marca}, modelo {self.modelo}, {self.portas} portas")

class Moto(Veiculo):
    def __init__(self, marca, modelo, cilindradas): 
        super().__init__(marca, modelo)
        self.cilindradas = cilindradas
    
    def objeto_moto(self):
        print(f"moto da {self.marca}, modelo {self.modelo}, com {self.cilindradas} cilindradas")





#criaçao de objeto exercicio 2
carro = Carro("volkswagem", "SUV", 4)
moto = Moto("Honda", "sport", 150)

#chamando o metodo da atividade 2
carro.objeto_carro()
moto.objeto_moto()



"""________________________________________________________--------"""

#EXERCÍCIO 3 – Sistema Bancário Simples#

class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
        
    def depositar(self, valor):
        self.saldo += valor
        print(f"Depositado: R${valor}. Saldo: R${self.saldo}")
        
    def sacar(self, valor):
        #logica base: verifica se tem dinheiro antes de subtrair
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"sacado: R${valor}. saldo: R${self.saldo}")
        else:
            print("Saldo insuficiente.")
    # ContaCorrente herda TUDO de ContaBancaria
class ContaCorrente(ContaBancaria):
    def sacar(self, valor):
        taxa = 2.00
        # O 'super()' chama o método sacar da classe pai, 
        # mas já envia o valor somado com a taxa. 
        # Assim, não precisamos repetir o 'if/else' aqui dentro.
        super().sacar(valor + taxa)

# ContaPoupanca também herda de ContaBancaria
class ContaPoupanca(ContaBancaria):
    def render_juros(self, taxa):
        # Pega o saldo atual e soma o rendimento (saldo * taxa)
        self.saldo += self.saldo * taxa
        print(f"Juros aplicados. Novo saldo: R${self.saldo}")

# --- Teste Rápido ---
# Criando João com 100 reais
cc = ContaCorrente("João", 100)
# João pede 10, mas o código envia 12 para o 'super().sacar()'
cc.sacar(10) 

# Criando Maria com 100 reais
cp = ContaPoupanca("Maria", 100)
# Aumenta o saldo em 5% (0.05) direto no atributo self.saldo
cp.render_juros(0.05)
