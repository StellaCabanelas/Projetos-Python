print('\033[0;35m-\033[m'*30)
print('\033[0;35m'+'VAMOS JOGAR'.center(30)+'\033[m')
print('\033[0;35m-\033[m'*30)

from random import randint

computador = randint(0,10)
jogador = int(input('Advinhe que n° estou pensando\nDigite um número: '))

palpite = 0

while jogador != computador:
    
    print('\033[0;31mERROU\033[m')
    jogador = int(input('Digite outro número: '))
    palpite += 1
    if jogador > computador:
        print('\033[36mMenos...Tente novamente\033[m')
    else:
        print('\033[33mMais...Tente novamente\033[m')    

print('\033[0;32mACERTOU!\033[m')    
print('Você teve {} palpites'.format(palpite))