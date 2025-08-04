def leiaint(msg='Digite um número inteiro: '):
    while True:
        try:
            inteiro = int(input(msg))
            return inteiro
        except (ValueError, TypeError):
            print('\033[0;31mErro! Digite um número inteiro válido.\033[m')
            continue
        except (KeyboardInterrupt):
            print('Usuario preferiu nao digitar esse numero')
            return 0

def leiafloat(msg='Digite um número real: '):
    while True:
        try:
            real = float(input(msg))
            return real
        except (ValueError, TypeError):
            print('\033[0;31mErro! Digite um número real válido.\033[m')
        except (KeyboardInterrupt):
            print('Usuario preferiu nao digitar esse numero')
            return 0

# Programa principal
inteiro = leiaint('Digite um número inteiro: ')
real = leiafloat('Digite um número real: ')
print(f'O valor inteiro digitado foi {inteiro} e o real foi {real}')
