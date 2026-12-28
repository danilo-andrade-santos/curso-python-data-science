# Colhendo as informações de produto e estoque
produto = input('Digite o nome do produto: ')
estoque = int(input('Digite a quantidade em estoque: '))
resposta = None

# Laço de repetição: Enquanto a variavel estiver colhendo o a string 's':
while resposta != 'n':
  # Colher resposta se deseja registrar venda
  resposta = input('Deseja registrar uma venda (s/n): ').lower()

  # Se a resposta for 's'
  if resposta == 's':
    # Colher a quantidade que deseja vender
    quantidade = int(input('Digite a quantidade que deseja vender: '))

    # Se quantidade de venda for maior que a quantidade de estoque:
    if quantidade <= estoque:
        # Subtraio o valor do estoque
        estoque -= quantidade
        # Imprimo a menssagem de venda registrada
        print(f'Venda registrada: {quantidade} unidades(s) de {produto}')
    # Se não
    else:
        # Imprimir estoque insuficiente
        print('Estoque insuficiente!')

# Imprimir o relatorio de venda
print('\nRelatório de estoque')
print('-----------------------')
print(f'Produto: {produto}')
print(f'Quantidade restante em estoque: {estoque}')
