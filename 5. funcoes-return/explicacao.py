def dobrar_lista(lista):
    """
    Recebe uma lista de números e retorna outra com os valores dobrados.
    """
    nova = []
    for item in lista:
        nova.append(item * 2)
    return nova

def calcular_media(*notas):
    """
    Recebe várias notas e retorna a média.
    """
    return sum(notas) / len(notas)

def saudacao(nome):
    """
    Retorna uma saudação personalizada.
    """
    return f"Olá, {nome}! Seja bem-vindo(a)."

# Exemplo de uso
print(dobrar_lista([1, 2, 3]))        # [2, 4, 6]
print(calcular_media(7.5, 8, 10))     # 8.5
print(saudacao("Maria"))             # Olá, Maria! Seja bem-vindo(a).
