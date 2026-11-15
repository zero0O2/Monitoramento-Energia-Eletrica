from dados.dados import imoveis

def Buscar_Imovel_Id(id_imovel):
    for imovel in imoveis:
        if id_imovel == imovel["id"]:
            return imovel
    return []