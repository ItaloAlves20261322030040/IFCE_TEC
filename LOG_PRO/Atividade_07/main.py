from perguntas import perguntas
from funcoes import exibir_menu, fazer_pergunta

def main():
    # Lista de opções válidas para formatação/exibição se necessário,
    # embora o funcoes.py já gerencie a validação interna.
    opcoes_letras = ["A", "B", "C", "D"]
    
    while True:
        opcao = exibir_menu()
        
        if opcao == "1":
            nome = input("\nDigite seu nome para começar: ")
            pontos = 0
            
            # Passa por cada pergunta usando a estrutura que você importou
            for numero, pergunta in enumerate(perguntas, start=1):
                print(f"\n--- Pergunta {numero} ---")
                
                # Chamamos a função do arquivo funcoes.py que já exibe 
                # a pergunta, valida a entrada e retorna se o usuário acertou
                acertou = fazer_pergunta(pergunta)
                
                if acertou:
                    pontos += 1
            
            # Mostrando pontuação do jogador ao final do quiz
            # len(perguntas): Conta automaticamente quantas perguntas existem na sua lista.
            # Assim, se você adicionar mais perguntas em perguntas.py, o código se adapta sozinho.
            print(f"\nFim de jogo, {nome}! Você acertou {pontos} de {len(perguntas)} perguntas.")
            
        elif opcao == "2":
            print("Não quer jogar, até mais !!!")
            break
        else:
            print("Para jogar ou não digite um opção válida, 1 ou 2.")
# garante que o jogo só comece quando você executar o arquivo principal.
if __name__ == "__main__":
    main()