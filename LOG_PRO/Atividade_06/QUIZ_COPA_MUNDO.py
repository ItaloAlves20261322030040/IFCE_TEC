#Perguntaas QUIZ COPA do MUNDO

perguntas = [
    {
        "enunciado": "Em que ano e país da América Latina foi realizada a primeira Copa do Mundo de Futebol?",
        "opcoes": ["Brasil em 1926", "Itália em 1930", "Uruguai em 1930", "Argentina em 1934"],
        "resposta": "C"
    },
    {
        "enunciado": "Qual seleção venceu a Copa do Mundo de 1962, conquistando seu segundo título mundial?",
        "opcoes": ["Alemanha", "Brasil", "Uruguai", "Argentina"],
        "resposta": "B"
    },
    {
        "enunciado": "Qual país sediou a Copa do Mundo de 2018",
        "opcoes": ["Alemanha", "África do Sul", "Brasil", "Rússia"],
        "resposta": "D"
    },
    {
        "enunciado": "Qual seleção é a maior campeã da história das Copas do Mundo?",
        "opcoes": ["Alemanha", "Itália", "Argentina", "Brasil"],
        "resposta": "D"
    },
    {
        "enunciado": "Quem foi o campeão da Copa do Mundo de 1998?",
        "opcoes": ["França", "Argentina", "Croácia", "Brasil"],
        "resposta": "A"
    },
    {
        "enunciado": "Qual país conquistou a Copa do Mundo de 2010?",
        "opcoes": ["Espanha", "Holanda", "Alemanha", "França"],
        "resposta": "A"
    },
    {
        "enunciado": "Qual seleção venceu a Copa do Mundo três vezes?",
        "opcoes": ["Brasil", "Alemanha", "França", "Itália"],
        "resposta": "D"
    },
    {
        "enunciado": "Em qual país aconteceu a Copa do Mundo de 2018?",
        "opcoes": ["Qatar", "Alemanha", "Rússia", "Japão"],
        "resposta": "C"
    },
    {
        "enunciado": "Qual seleção venceu a Copa do Mundo de 1986, liderada por Diego Maradona?",
        "opcoes": ["Brasil", "Alemanha", "Argentina", "Uruguai"],
        "resposta": "C"
    },
    {
        "enunciado": "Qual foi a única seleção africana a sediar uma Copa do Mundo até hoje?",
        "opcoes": ["Marrocos", "Egito", "Nigéria", "África do Sul"],
        "resposta": "D"
    }
]

#2 - Menu principal onde o programa perguntará se jogador que jogar, só com duas opçoões.
#Valide que a opção digitada seja 1 ou 2

while True:
    print("\n=== MENU do JOGO ===")
    print("1 - Jogar")
    print("2 - Sair")

    opcao = int(input("Escolha uma das opções para jogar: "))

    if opcao == 1: 
        print("Vamos ao jogo")
        while True: #Use while True com break para manter o menu ativo
            #validação no nome do jogador se tem mais de 2 caracteres pelo menos
            nome = input("Digite seu nome (mínimo de 2 caracteres)")
            if len(nome)>=2:
                break
            print("Nome inválido jogador, seu nome tem que ter pelo menos 2 caracteres.")

        pontos = 0
        opcoes = ["A","B","C","D"]

        #Criando dois for aninhads, um for para passar pelas perguntas e outro for para exibir as  opções A, B, C, D
        for numero, pergunta in enumerate(perguntas, start=1):
            print(f"\n--- Pergunta {numero} ---")
            print(pergunta["enunciado"])
            for i, opcao_texto in enumerate(pergunta["opcoes"]):
                print(f"{opcoes[i]}) {opcao_texto}")

        #Validadndo cada resposta do usuário e vrificando se errou ou acertou
            while True:
                resposta_usuario = input("Sua resposta: ").strip().upper()
                if resposta_usuario in opcoes:
                    break
                print("Opção inválida! Por favor, digite A, B, C ou D.")
                
            if resposta_usuario == pergunta["resposta"]:
                print("Parabéns, você acertou!")
                pontos += 1
            else:
                print(f"Errou. A resposta correta era: {pergunta['resposta']}")

        #Mostrando pontuação do jogador.
        print(f"\nFim de jogo, {nome}! Você acertou {pontos} de {len(perguntas)} perguntas.")

    elif opcao == 2: #Se o usuário escolher 2, encerre o programa com uma mensagem de despedida
        print("Não quer jogar, até mais !!!")
        break
    else:
        print("Para jogar ou não digite um opção válida, 1 ou 2.") 




