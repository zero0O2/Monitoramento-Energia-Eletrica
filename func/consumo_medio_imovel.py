from func.bucar_registros_imovel import Bucar_Registros_Imovel

def Consumo_Medio_Imovel(id_imovel):
    registros = Bucar_Registros_Imovel(id_imovel)

    registros_imovel = []
    soma_registros_kwh = 0

    for registro in registros:
        if registro["id_imovel"] == id_imovel :
            registros_imovel.append(registro)
            soma_registros_kwh += registro["kwh"]

    if len(registros_imovel) == 0 : return 0
    
    return soma_registros_kwh/len(registros_imovel)