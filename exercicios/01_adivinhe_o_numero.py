# Dica biblioteca random
import random

# Declarando a variavel de palpite e de número aleatório
numero_aleatorio = random.randint(1, 10)
palpite = None

# Laço de repetição: Enquanto palpite for diferente do número aleatório
while palpite != numero_aleatorio:
  # Colher o palpite do usuario
  palpite = int(input('Tente advinhar um número entre 1 e 10: '))

  # Se palpite for igual ao numero aleatório
  if palpite == numero_aleatorio:
    # Imprimir uma menssagem de acerto
    print('Parabéns, você acertou!')

  # Se não:
  else:
    # Imprimir uma menssagem de erro
    print('Número errado, tente novamente!')
