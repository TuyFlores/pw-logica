alunos = {}

def cadastrar (nome, nota):
    alunos[nome] = nota

def buscar(nome):
    return alunos.get(nome)

def media_geral():
    if len(alunos) == 0:
        return None
    return sum(alunos.value()) / len(alunos)

cadastrar("Ana", 8.5)
cadastrar("Bruno", 6.0)
cadastrar("Carla", 9.2)

print(f"Nota da Ana: {buscar('Ana')}")
print(f"Nota do Diego: {buscar('Diego')}")
print(f"Media geral: {media_geral():.2f}")