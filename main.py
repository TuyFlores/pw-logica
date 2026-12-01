agenda = {}

agenda["Ana"]       = "51 99999-1111"
agenda["Bruno"]     = "51 98888-2222"
agenda["Carla"]     = "51 97777-3333"

print("Telefone de Ana", agenda["Ana"])
print("Telefone de Diego:", agenda.get("Diego", "Não cadastrado"))

agenda["Bruno"] = "51 96666-4444"

del agenda["Carla"]

print("\n===== AGENDA =====")
for nome, telefone in agenda.items():
    print(f"{nome}: {telefone}")

print(f"\nTotal de contatos: {len(agenda)}")

if "Ana" in agenda:
    print("Ana está na agenda.")