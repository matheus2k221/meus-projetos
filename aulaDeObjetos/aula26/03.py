print("Olá voce esta no Amorim Multi marcas!")
print("Para começar seu atendimento precisamos das informações pedidas a baixo: ")
class carro:
    def __init__ (self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
    def apresentacaoCarro (self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Ano: {self.ano}")



#tipos de carros ex: suv, sedan (...)
#enttradas das marcas de carro do cliente
marca_disponiveis = ["audi" , "volks" , "bmw" ]



marcaDoUsuario = input("digite a marca do seu carro: ").strip().lower()
'''
1. .strip() (O "Faxineiro")
A função strip() remove todos os espaços em branco extras no início e no final da frase ou palavra.
Por que usar? Imagine que o usuário digite "  audi ". Sem o strip(), o Python vai entender que a marca é "  audi " (com espaços), 
e não "audi". Isso faria com que a sua verificação na lista de marcas disponíveis falhasse, pois "  audi " é diferente de "audi".

2. .lower() (O "Padronizador")
A função lower() transforma todos os caracteres da palavra em letras minúsculas.
Por que usar? No Python, "Audi", "AUDI" e "audi" são três coisas completamente diferentes. 
Se a sua lista de marcas disponíveis está escrita em minúsculo (["audi", "volks", "bmw"]), e o usuário digitar "AUDI", 
o programa dirá que a marca não existe. Ao usar .lower(), você garante que tudo o que for digitado seja convertido para 
minúsculo antes de ser comparado.
'''

modeloUsuario = input("qual o tipo do carr (Ex: SUV, SEDAN, CAMINHONETE): ").strip()

#entradas de modelo
anoUsuario = int(input("qual ano do veiculo: ")) 


mostrarDados1 = carro(marcaDoUsuario, modeloUsuario, anoUsuario)


mostrarDados1.apresentacaoCarro()
print("Informações Salvas com sucesso!!")
#-------------------------------

servicos = input("\nDeseja agendar um serviço agora/ (sim/nao): ").strip().lower()
if servicos == "sim":
    print("Vamos prosseguir com seu agendamento!!")
else:
    print("obrigado por ter visitado nosso site, volte sempre!! ")

    
#class servicos:
    #def __init__ (self,)