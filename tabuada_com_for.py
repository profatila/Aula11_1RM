numero = int(input("Digite o número da tabuada: "))

print("--- Tabuada do número: {numero} ---")

#o for gera numeros na faixa (range) de 1 até 10
for i in range(1, 11):    
    print(f"{i} x {numero} = {i * numero}")

#estamos fora do loop
print("-- Fim da tabuada! --")