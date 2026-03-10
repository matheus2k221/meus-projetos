## 1. Definição da classe
#A classe `Aluno` representa um estudante com duas notas, permitindo calcular média, verificar situação e exibir seus dados...

print("Bem vindo Aluno! chegou o momento de calcularmos sua media anual!!")

class Aluno:
    def __init__(self, nome, idade, nota1, nota2):
        self.nome = nome
        self.idade = idade
        self.nota1 = nota1
        self.nota2 = nota2

    def CalculoMedia(self):
        return(self.nota1 + self.nota2)/2


    def situacao (self):
        media = self.CalculoMedia()
        if media >= 7:
            return "Aprovado"
        elif media >= 5:
            return "Recunperação"
        else:
            return "reprovado"

    def dados(self):
        print("\n--- Relatorio do Aluno ---")
        print(f"Aluno: {self.nome}")
        print(f"Idade: {self.idade}")
        print(f"Média: {self.CalculoMedia():.1f}")
        print(f"Situação: {self.situacao()}")



#coleta de dados
nome = str(input("Digite seu nome: ")) .strip().title()
idade = input(" qual sua idade? DD/MM/AAAA ")
n1 = input("digite sua primeira nota: ").replace(',', '.')
nota1 =float(n1)

n2 = input("digite sua segunda nota: ").replace(',', '.')
nota2 = float(n2)



# instacia do objeto
# Aqui criamos o "aluno" usando a "receita" da classe Aluno
aluno = Aluno(nome, idade, nota1, nota2)

# chamada dos metodos
aluno.dados()
print("\n----------------------\n")