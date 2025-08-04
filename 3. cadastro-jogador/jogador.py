total = []

while True:
    gols = list()
    dados_jogador = dict()
    cont = 0

    dados_jogador['nome do jogador'] = str(input('Nome do jogador: '))
    partidas = int(input(f'Qtd de partidas de {dados_jogador["nome do jogador"]}: '))

    while cont < partidas:
        g = int(input(f'Quantos gols {dados_jogador["nome do jogador"]} fez na {cont+1}ª partida? '))
        gols.append(g)
        cont += 1

    dados_jogador['partidas'] = partidas
    dados_jogador['gols'] = gols[:]
    dados_jogador['Total de gols'] = sum(gols)

    total.append(dados_jogador.copy())

    r = input('Deseja continuar? [S/N] ')
    if r in 'Nn':
        break

print('='*50)
print(f'{"cod":<5} {"nome":<20} {"gols":<15} {"total":<10}')
print('-'*50)
for k, jogador in enumerate(total):
    print(f'{k:<5} {jogador["nome do jogador"]:<20} {str(jogador["gols"]):<15} {jogador["Total de gols"]:<10}')

print('-'*50)

# MOSTRAR DETALHES DE CADA JOGADOR
while True:
    busca = int(input('Mostrar dados de qual jogador? (999 para parar) '))
    if busca == 999:
        break
    if busca >= len(total):
        print('ERRO! Jogador não encontrado.')
    else:
        print(f'-- LEVANTAMENTO DO JOGADOR {total[busca]["nome do jogador"]}:')
        for i, g in enumerate(total[busca]["gols"]):
            print(f'   No jogo {i+1} fez {g} gols.')
    print('-'*50)
