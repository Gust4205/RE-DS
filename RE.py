# COPIE E COLE ESTE ENUNCIADO NO TERMINAL EM UM ARQUIVO .py. Para executar no terminal use "python3 nome_arquivo.py"
# Use somente o Classroom e o GitHub. Uso do Google ou qualquer tipo de IA = zero!
# Link GitHub professor: https://github.com/profpatrickoli/1TRI-DesSistemas

# 1) (0,5 p) Crie variáveis para armazenar seu nome, nota da prova escrita, série e turma. Após isso, mostre no terminal uma mensagem personalizada se apresentando.
print("Olá Mundo!")
nome = "Gustavo"
nota = 1.7
serie = 3 
turma = "DSb"
print("Olá, meu nome é", nome, ", minha nota é", nota, "e sou da turma", serie,turma )

# 2)(0,5 p) Crie uma lista com 3 atividades que você gosta de fazer no final de semana.

atividades = ["joga", "dormi", "escuta musica"]

# 3) (1,0 p) Crie uma condição que verifica se sua nota da prova é maior que a média 1,8.

if nota >= 1.8:
    print("Parabéns")
else:
    print("Recuperação")

    # 4) (1,0 p) Crie uma função mostra no terminal a quantidade de litros de água que devem ser consumidos diariamente por uma pessoa. Depois execute a função colocando um peso como parâmetro.
# Para calcular, siga a fórmula: qtd_litros = 0,035 * peso.

def calcular_consumo_agua(peso):
    qtd_litros = 0.035 * peso
    print(f"As pessoas devem beber", qtd_litros, "litros de água por dia.")

calcular_consumo_agua(70)

# 5) (1,0 p) Crie um código que verifica se "estudar" existe na lista criada da questão 2. Use o laço de repetição que preferir.

if "estudar" in atividades:
    print("A palavra 'estudar' existe na lista.")
else:
    print("A palavra 'estudar' não foi encontrada.")
  






