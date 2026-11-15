from dados.dados import registros

def Bucar_Registros_Imovel(id_imovel):
    registros_busca = []
    for registro in registros:
        if registro["id_imovel"] == id_imovel:
            registros_busca.append(registro)

    return registros_busca