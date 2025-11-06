numeros = []
i = 0

while i < 5:
    n = float(input(f"Digite o {i+1}º número: "))
    numeros.append(n)
    i += 1

media = sum(numeros) / len(numeros)

print(f"\nA média dos números é: {media:.2f}")
print("Números acima da média (>= 6):")

for n in numeros:
    if n >= 6:
        print(n)
