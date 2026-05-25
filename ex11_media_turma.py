notas = []
continuar = "s"

while continuar.lower() == "s":
    nota = float(input("Digite a nota: "))
    notas.append(nota)
    continuar = input("Deseja continuar? (s/n): ")

quantidade = len(notas)
media = sum(notas) / quantidade
maior = max(notas)
menor = min(notas)

print(f"\nQuantidade de notas: {quantidade}")
print(f"Média da turma: {media:.1f}")
print(f"Maior nota: {maior}")
print(f"Menor nota: {menor}")
