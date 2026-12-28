# Importar a função randint da biblioteca random
from random import randint

# Declarar a variavel de numero de tentativas, numero aleatório e palpite.
tentativas = 5
numero_aleatorio = randint(1, 50)
palpite = None
# Laço de repetição: Para cada tentativa das 5 que temos.
for tentativa in range(1, tentativas + 1):
  # Colher o palpite do usuario
  palpite = int(input(f'Adivinhe o número entre 1 e 50 (tentativa {tentativa} de {tentativas}): '))

  # Se o palpite for igual ao número aleatório:
  if palpite == numero_aleatorio:
    # Imprimir menssagem de parabéns
    print(f'Parabéns, você acertou o número {numero_aleatorio} !')
    # Break para encerrar o laço
    break

  # Se o palpite for menor que o número aleatório:
  elif palpite < numero_aleatorio:
    # Imprimir palpite muito baixo
    print('Numero muito baixo!')

  # Se não:
  else:
    # Imprimir número muito alto
    print('Número muito alto!')

# Se não:
else:
  # Imprimir número de tentativas excedido, o número é:
  print(f'Você excedeu o número de tentativas, o número era: {numero_aleatorio}')
