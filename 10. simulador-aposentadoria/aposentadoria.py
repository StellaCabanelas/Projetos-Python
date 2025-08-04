import datetime

ano_atual = datetime.date.today().year
dados = dict()

dados['Nome'] = str(input('Nome: '))
nasc = int(input('Ano de Nascimento: '))
dados['Idade'] = ano_atual - nasc

dados['CTPS'] = int(input('Carteira de Trabalho (0 não tem): '))

if dados['CTPS'] != 0:
    dados['Ano de Contratação'] = int(input('Ano de Contratação: '))
    dados['Salário'] = float(input('Salário: R$ '))
    dados['Aposentadoria'] = (dados['Ano de Contratação'] + 35) - nasc

print('\n--- DADOS DO FUNCIONÁRIO ---')
for k, v in dados.items():
    print(f'{k} tem o valor de {v}')

# Mensagem final clara
if dados['CTPS'] != 0:
    print(f"{dados['Nome']} vai se aposentar com {dados['Aposentadoria']} anos.")
