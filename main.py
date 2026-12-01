def situacao(nota):
    if nota >= 7:
        return "Aprovado"
    elif nota >= 5:
        return "Recuperação"
    else:
        return "Reprovado"
    

nome = input("Qual nome do aluno(a):")
nota = float(input("Qual sua nota:"))
print(f"O nome é: {nome} e a nota foi: {nota}")
print(situacao(nota))