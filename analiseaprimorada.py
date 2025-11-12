numeros = []

while len(numeros) < 15:
    try:
        n = int(input(f"Digite o {len(numeros) + 1}° número: "))
        if n in numeros:
            print("Número repetido, digite outro número.")
        else:
            numeros.append(n)
    except ValueError:
        print("Por favor, digite um NÚMERO.")

numeros.sort()

print("\nNúmeros em ordem crescente:", numeros)
print("Maior número:", max(numeros))
print("Menor número:", min(numeros))
print("Soma dos números:", sum(numeros))
print("Média dos números:", round(sum(numeros) / len(numeros), 2))

pares = 0
impares = 0
for n in numeros:
    if n % 2 == 0:
        pares += 1
    else:
        impares += 1

print("Quantidade de números pares:", pares)
print("Quantidade de números ímpares:", impares)