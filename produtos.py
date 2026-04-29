soma = contador = quantidade = menor = 0
nome = ' '
while True:
    print(' ' * 5)
    print('Lojão'.center(30, ' '))
    print(' ' * 5)
    nomeProduto = str(input('Nome do produto: '))
    produto = float(input('Preço: R$ '))
    if produto > 1000:
        contador += 1
    soma += produto
    quantidade += 1
    if quantidade == 1:
        menor = produto
        nome = nomeProduto
    else:
        if produto < menor:
            menor = produto
            nome = nomeProduto
    resposta = ' '
    while resposta not in 'SN':
        resposta = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if resposta == 'N':
        break
print(('--' * 5).center(30, ' '))
print('FIM DO PROGRAMA'.center(30, ' '))
print(('--' * 5).center(30, ' '))
print(f'O total da compra foi R${soma:.2f}')
print(f'Temos {contador} produto(s) custando mais de R$1000.00')
print(f'O produto mais barato foi "{nome}" que custa R${menor:.2f}')
