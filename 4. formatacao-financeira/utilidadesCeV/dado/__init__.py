'''def leiadinheiro():
    while True:
        valor = input('Digite um numero:').strip().replace(',', '.')
        if valor.isnumeric() == True:
            break
        else:
            print('INSIRA UM VALOR NUMERICO')
    return valor

leiadinheiro()'''

def leiadinheiro(msg):
    while True:
        entrada = input(msg).strip().replace(',', '.')
        
        # Verifica se só tem números e no máximo um ponto
        if entrada.count('.') <= 1 and entrada.replace('.', '').isnumeric():
            return float(entrada)
        else:
            print('\033[0;31mERRO: Por favor, digite um número válido.\033[m')
