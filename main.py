frase = input("Digite uma frase: ")

palavras = frase.lower().split()
contagem = {}

for palavras in palavras:
    if palavras in contagem:
        contagem[palavras] += 1

    else:
        contagem[palavras] = 1

for palavras, quatidade in contagem.intens():
    print(f"{palavras}: {quatidade}")