def numero_maior(a, b):
    if a > b:
        return a
    else:
        return b

a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))

print("O maior número é:", numero_maior(a, b))
