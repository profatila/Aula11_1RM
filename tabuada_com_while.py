numero = int(input("Digite o número da tabuada: "))

#variavel que controla o INICIO da repetição/loop
i = 1

print("--- Tabuada do número: {numero} ---")

while i <= 10:
    print(f"{i} x {numero} = {i * numero}")
    i += 1 
    # i = i +1

print("Fim da tabuada!")