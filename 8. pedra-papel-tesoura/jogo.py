import time
import random

print('\033[0;34m-*\033[m'*20)
print("\033[0;35m       VAMOS BRINCAR DE JOKENPÔ?\033[m")
print('\033[0;34m-*\033[m'*20)

time.sleep(1)
escolha = input('\033[0;35mESCOLHA PEDRA, PAPEL OU TESOURA:\n\033[m').strip().upper()

if escolha not in ['PEDRA', 'PAPEL', 'TESOURA']:
    print('\033[0;31mOPÇÃO INVÁLIDA!\033[m')
else:
    time.sleep(1)
    print('\033[0;35mMINHA VEZ!\033[m')
    time.sleep(1)
    print('\033[0;36m-\033[0;31m'*20)
    print('\033[0;36mPROCESSANDO\033[0;31m')
    print('\033[0;36m-\033[0;31m'*20)
    time.sleep(2)

    computador = random.choice(['PEDRA', 'PAPEL', 'TESOURA'])
    print(f'\033[0;35mEU ESCOLHI {computador}\033[m')

    if escolha == computador:
        print('\033[0;33mDEU EMPATE!\033[m')
    elif (escolha == 'PEDRA' and computador == 'TESOURA') or \
         (escolha == 'PAPEL' and computador == 'PEDRA') or \
         (escolha == 'TESOURA' and computador == 'PAPEL'):
        print('\033[0;32mVOCÊ GANHOU!\033[m')
    else:
        print('\033[0;31mVOCÊ PERDEU!\033[m')
