#Inicialização das listas
lista_de_alunos = []
lista_de_notas = []

#Pergunte quantos alunos serão cadastrados, valide que seja entre 1 e 30
while True:
    qtd_alunos = int (input("Quantos alunos serão cadastrados, poderão ser cadastrados no máximo de 30 alunos: "))
    if 1<= qtd_alunos<=30:
        break
    print("Só poderão ser cadastrados até 30 alunos, digite um número de alunos até 30.")

#Cadastro de ALuno e suas respectivas notas
for i in range(qtd_alunos):
    print("Cadastre o aluno:", {i+1})   

    #Validação do tamanho do nome do aluno( Nome — mínimo 3 caracteres )
    while True:
        nome = input("Digite o nome do aluno: ")
        if len(nome)>=3:
            lista_de_alunos.append(nome)
            break
        print("Nome do aluno deve ter pelo menos 3 caracteres.")

    #Validação da nota digitada para o aluno
    while True:
        nota = float(input("Digite qual a nota do aluno: "))
        if 0 < nota <=10:
            lista_de_notas.append(nota)
            break
        print("Dgite novamente, nota deve está entre 0 e 10.")

#Exibindo as listas de nome e notas de alunos
print("\nAlunos",lista_de_alunos)
print("\nNotas", lista_de_notas)

#Etapa 2 — Correção - Após o cadastro, ofereça a opção de corrigir uma nota:
print("\nCaso sua nota esteja errada, você poderá solcitar a correção, indicando qual posição deve ser corrigida. \n")

#Exiba todos os alunos com suas posições e notas usando enumerate()
#Fui em busca de como  conseguir imprimir o nome do aluno e a sua respectiva nota,pois estva somente listando a mesma nota para todos, foi quando encontrei o zip dentro deu enumerate para poder passar as duas listas.
for i, (nome, nota) in enumerate(zip(lista_de_alunos, lista_de_notas)):
        print(f"{i+1}º aluno: {nome}: {nota}")

#Pergunte qual posição deseja corrigir — valide que seja um índice válido
while True:
    posicao_usuario = int(input("\nIndique em que posição está o aluno(a) ter a sua nota corrigida,caso não haja ajuste, digite 0 para continuar: "))
    if posicao_usuario == 0:
        break # Sai da correção e vai para o relatório
    posicao = posicao_usuario - 1 #incrementei 1 a posiçao pois acima ajustei o print a mostras a posição partor de 1º na linha 42, isso induziria ao erro o usuario digitar posição.
    if 0 <= posicao <= len(lista_de_alunos):
        nova_nota = float(input(f"\nDigite a nova nota para ajuste, ela deverá está entre 0 e 10: "))
        if 0 <= nota <= 10:
            lista_de_notas[posicao] = nova_nota
            
            #Após ajuste vou mmostrar a lista com a not atualizada
            for i, (nome, nota) in enumerate(zip(lista_de_alunos, lista_de_notas)):
                print(f"{i+1}º aluno: {nome}: {nota}")

            print("\nNota atualizada com sucesso\n\n!")
            break
        print("Erro: A nota deve estar entre 0 e 10.")
    else:
        print("\n\nNão existe a posição indicada !!!\n\n")

#Etapa 3 - Gere um relatório completo exibindo:
#1 . Lista completa — nome e nota de cada aluno com enumerate(), exibindo a situação.
       
print ("====================================")  
print ("========= SISTEMA DE TURMA =========")  
print ("====================================")  

print ("\n\n=== LISTA DE ALUNOS POR SITUAÇÃO ===")    

for i, (nome,nota) in enumerate(zip(lista_de_alunos,lista_de_notas)):
    if nota >= 9:
        situacao = "Excelente"
    elif nota >=7:
        situacao = "Bom"
    elif nota >= 6:
        situacao = "Aprovado"
    else:
        situacao="Reprovado"
    print(f"{i+1}. {nome:<10} | Nota: {nota:>4.1f} | {situacao}")
        
# 2. Estatísticas gerais:
    
#Criando variáveis para controle das estatísticas
total_alunos = len(lista_de_alunos) 
media_turma =  sum(lista_de_notas)/total_alunos   
maior_nota = max(lista_de_notas) 
menor_nota = min(lista_de_notas)

 #Identificando que aluno tirou a maior e menor nota:          
aluno_maior = lista_de_alunos[lista_de_notas.index(maior_nota)]
aluno_menor = lista_de_alunos[lista_de_notas.index(menor_nota)]

#rCiando varáveis para guardar informações de alunos (Aprovados. reprovados e quantos tiraram nota dez)  
aprovados = 0
reprovados = 0
notas_dez = 0
#pecorrendo nota de todos os alunos e verificando
for nota in lista_de_notas:
    if nota >= 6:
        aprovados += 1
    else:
        reprovados += 1
    if nota == 10:
        notas_dez += 1


print("\n=== ESTATÍSTICAS ===")
print(f"Total de alunos : {total_alunos}")
print(f"Média da turma  : {media_turma:.2f}")
print(f"Maior nota      : {maior_nota} — {aluno_maior}")
print(f"Menor nota      : {menor_nota} — {aluno_menor}")
print(f"Aprovados       : {aprovados}")
print(f"Reprovados      : {reprovados}")
print(f"Notas 10        : {notas_dez}")

# 3. Ranking Top e Ordem alfabética e desafios

# Usando o sorted com reverse=True para pegar as maiores notas da lista
ranking = sorted(lista_de_notas, reverse=True)[:3]
print("\n=== RANKING TOP 3 NOTAS ===")
for i, nota in enumerate(ranking):
    print(f"{i+1}º lugar: {nota}")

#usando sorted para não mudar a lista original
lista_ordenada = sorted(lista_de_alunos)
print("\n=== ORDEM ALFABÉTICA ===")
print(lista_ordenada)
print("="*40)