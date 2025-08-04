lista = []
dados = []
notas = []
cont = 0

while True:
    dados.append(input('Nome: '))
    notas.append(int(input('Nota 1: ')))
    notas.append(int(input('Nota 2: ')))
    dados.append(notas[:])
    lista.append(dados[:])

    r = input('Deseja continuar? [S/N]')

    if r in 'Nn':
        break

    dados.clear()
    notas.clear()

    cont += 1

print('-'*32)
print(f'{"No."} {"Nome":>12} {"Média":>15}')
print('-'*32)

for i, pessoa in enumerate(lista):
    media = (pessoa[1][0] + pessoa[1][1]) / 2
    print(f'{i:<4} {pessoa[0]:>10} {media:>15.1f}')

#mostrar as notas
while True:
    r = int(input('Mostrar notas de qual aluno? (999 interrompe)'))

    if r == 999:
        break

    print(f'Notas de {lista[r][0]} são {lista[r][1]}')
    print('-'*30)

