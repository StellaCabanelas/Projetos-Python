print('='*30)
print('JOGAR NA MEGA SENA'.center(30))
print('='*30)

jogos = int(input('Quantos jogos você quer que eu sorteie? '))

import random
from time import sleep

for i in range(0,jogos):
    print(f'Jogo {i+1}: {random.sample(range(1,60), 6)}')
    sleep(1)

