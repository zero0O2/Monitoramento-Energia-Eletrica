def Pegar_Ano_Mes_Registro(registro):
    try:
        ano = int(registro["data"].split('-')[0])
        mes = int(registro["data"].split('-')[1])
        return ano,mes
    except Exception as e:
        print("Erro ao buscar data",e)