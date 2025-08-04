def votos(ano):
    from datetime import date
    atual = date.today().year
    idade = atual - ano
    print(f'Com {idade} anos: ', end='')
    if idade < 16:
        return 'VOTO NEGADO'
    elif 16 <= idade < 18 or idade >= 60:
        return 'VOTO OPCIONAL'
    else:
        return 'VOTO OBRIGATÓRIO'

n = int(input('Digite um ano: '))
print(votos(n))