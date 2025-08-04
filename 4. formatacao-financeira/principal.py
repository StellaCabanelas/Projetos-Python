from utilidadesCeV import moeda
from utilidadesCeV.dado import leiadinheiro

valor = leiadinheiro('Digite um valor: R$ ')
moeda.resumo(valor, 10, 20)