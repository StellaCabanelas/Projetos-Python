import pyperclip

#Suponha que você já tenha copiado o endereço inteiro para a área de transferência
endereco_completo = pyperclip.paste().strip()

#Exemplo: "Salvador, Bahia, 40349550, Brasil"
partes = endereco_completo.split(',')

cidade = partes[0].strip()
estado = partes[1].strip()
cep = partes[2].strip()

#Dicionário com siglas dos estados
siglas = {
    "Acre": "AC", "Alagoas": "AL", "Amapá": "AP", "Amazonas": "AM", "Bahia": "BA",
    "Ceará": "CE", "Distrito Federal": "DF", "Espírito Santo": "ES", "Goiás": "GO",
    "Maranhão": "MA", "Mato Grosso": "MT", "Mato Grosso do Sul": "MS", "Minas Gerais": "MG",
    "Pará": "PA", "Paraíba": "PB", "Paraná": "PR", "Pernambuco": "PE", "Piauí": "PI",
    "Rio de Janeiro": "RJ", "Rio Grande do Norte": "RN", "Rio Grande do Sul": "RS",
    "Rondônia": "RO", "Roraima": "RR", "Santa Catarina": "SC", "São Paulo": "SP",
    "Sergipe": "SE", "Tocantins": "TO"
}

estado_sigla = siglas.get(estado, '??')

print(f'CIDADE: {cidade}')
print(f'ESTADO: {estado_sigla}')
print(f'CEP: {cep}')
