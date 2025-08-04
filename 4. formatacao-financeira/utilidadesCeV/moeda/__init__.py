def aumentar(n = 0, valor = 0, Form=True):
    n = n*(valor/100) + n
    if Form==True:
        return moeda(n)
    else:
        return n

def diminuir(n = 0, valor = 0, Form=True):
    n = n - n*(valor/100)
    if Form==True:
        return moeda(n)
    else:
        return n


def dobro(n = 0, Form=True):
    n = n*2
    if Form==True:
        return moeda(n)
    else:
        return n


def metade(n = 0, Form=True):
    n = n/2
    if Form==True:
        return moeda(n)
    else:
        return n


def moeda(n = 0, moeda = 'R$'):
    return f'{moeda}{n:.2f}'.replace('.',',')


def resumo(valor, dim, aum):
    print('-'*30)
    print('RESUMO DO VALOR'.center(30))
    print('-'*30)
    print(f'Preço analisado: {valor:<}')
    print(f'Dobro do preço: {dobro(valor):<30}')
    print(f'Metade do preço: {metade(valor):<30}')
    print(f'Diminuição de {dim}%: {diminuir(valor,dim):<30}')
    print(f'Aumento de {aum}%: {aumentar(valor,aum):<30}')