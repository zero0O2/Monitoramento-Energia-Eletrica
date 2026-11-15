from func.pegar_ano_mes_registro import Pegar_Ano_Mes_Registro

def Lista_Registros_Data_Decrescente(lista):
    for i in range(len(lista)):
        for j in range(i+1,len(lista)):
            ano_i,mes_i = Pegar_Ano_Mes_Registro(lista[i])
            ano_j,mes_j = Pegar_Ano_Mes_Registro(lista[j])
            if ano_j > ano_i or (ano_j == ano_i and mes_j > mes_i):
                lista[i],lista[j] = lista[j],lista[i]
    return lista