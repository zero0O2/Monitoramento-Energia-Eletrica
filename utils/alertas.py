from dados.dados import imoveis, registros
from func.calcular_porcentagem_eco import Calcular_Porcentagem_Eco
from func.bucar_registros_imovel import Bucar_Registros_Imovel
import func.formatacao_textos as texto

def Alertas():
    texto.titulo("Alertas",55)
    if len(imoveis) == 0: print("Nenhum imovel encontrado")

    for imovel in imoveis:
        registro_do_imovel = Bucar_Registros_Imovel(imovel["id"])

        print("\n"+"="*47)
        print(f"|{f"{imovel["nome"].upper()} - META {imovel['meta_kwh']}": ^45}|")
        print(f"|{'':^45}|")
        print(f"|{"id":^15}{"kwh":^15}{"data":^15}|")
        print("="*47)

        for registro in registro_do_imovel:
            porcentagem_kwh = Calcular_Porcentagem_Eco(imovel["meta_kwh"],registro["kwh"])
            if porcentagem_kwh < 0 :
                continue

            print(f"|{registro["id"]:^15}{registro["kwh"]:^15}{registro["data"]:^15}|")

            if porcentagem_kwh == 0:print(f"|{f'0.0 de consumo, atenção':^45}|")
            elif porcentagem_kwh < 15:print(f"|{f'Leve aumento de {porcentagem_kwh:.1f}%':^45}|")
            elif porcentagem_kwh < 30:print(f"|{f'Aumento de {porcentagem_kwh:.1f}% - ALERTA':^45}|")
            elif porcentagem_kwh >= 30:print(f"|{f'Grande aumento de {porcentagem_kwh:.1f}% - CRITICO':^45}|")

            print(f"|{'':.^45}|")