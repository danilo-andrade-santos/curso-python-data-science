# Declarar os dois número
numero_inicial = int(input('Digite o número inicial: '))
numero_final = int(input('Digite o número final: '))

# Declarar a variavel soma
soma = 0

# Verificar se o numero inicial é maior que o final, em caso positivo fazer a inversão
if numero_inicial > numero_final:
  numero_inicial, numero_final = numero_final, numero_inicial

# Laço para fazer a soma dos números impares
for numero in range(numero_inicial, numero_final + 1):

  # Lógica que verifique qual numero é impar e faça a sua soma.
  if numero % 2 != 0:
    soma += numero

print(f'A soma dos números ímpares entre {numero_inicial} e {numero_final}, é: {soma}')
