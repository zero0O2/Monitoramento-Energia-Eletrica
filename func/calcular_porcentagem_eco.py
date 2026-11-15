#Usa pra saber qual a diferença em porcentagem de um valor pro outro
#Ex: (200,140) -> return -30 diminuiu 30%
#Ex: (25,50) -> return 100 aumenntou 100%

#nao usar como forma de caucular % de algo ex: 30% de 100,
#funcao calcula a diferença que teve do valor um pro dois em % 

#se tiver um erro ex: x/0 (divisao por zero) retorna zero

def Calcular_Porcentagem_Eco(valor1,valor2):
    if valor1 == 0 or valor2 == 0: return 0
    porcentagem = (valor2-valor1)/valor1*100
    return porcentagem