import random
import os

# Função de Forca
def jogar_forca():
    print("JOGO DA FORCA")
    print("Escolha o tema:")
    print("1 - Alimentos")
    print("2 - Ferro Velho")
    print("3 - Mercado")
   
    tema = input("Digite o número do tema (1-3): ")
   
    if tema == '1':
        arquivo = 'alimentos.txt'
    elif tema == '2':
        arquivo = 'ferro_velho.txt'
    elif tema == '3':
        arquivo = 'mercado.txt'
    else:
        print("Tema inválido! Voltando ao menu.")
        return

    # Lê as palavras do arquivo
    try:
        with open(arquivo, 'r', encoding='utf-8') as f:
            palavras = [linha.strip().lower() for linha in f]
    except FileNotFoundError:
        print(f"Arquivo {arquivo} não encontrado! Verifique se o arquivo está no diretório.")
        return

    palavra_secreta = random.choice(palavras)
    letras_descobertas = ["_" for _ in palavra_secreta]
    erros = 0
    letras_tentadas = []

    # Loop do jogo da forca
    while erros < 6 and "_" in letras_descobertas:
        print("\nPalavra:", " ".join(letras_descobertas))
        print(f"Erros: {erros}/6")
        tentativa = input("Digite uma letra: ").lower()

        if tentativa in letras_tentadas:
            print("Você já tentou essa letra!")
            continue
       
        letras_tentadas.append(tentativa)

        if tentativa in palavra_secreta:
            for i, letra in enumerate(palavra_secreta):
                if letra == tentativa:
                    letras_descobertas[i] = tentativa
        else:
            erros += 1 # Lógica de erros corrigida
            print(f"Letra errada! Você tem {6 - erros} tentativas restantes.")

    if "_" not in letras_descobertas:
        print(f"\nParabéns! Você acertou: {palavra_secreta}")
    else:
        print(f"\nVocê foi enforcado! A palavra era: {palavra_secreta}")

jogar_forca()
