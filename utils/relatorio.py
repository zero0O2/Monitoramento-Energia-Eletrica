from dados.dados import imoveis,registros
from func.bucar_registros_imovel import Bucar_Registros_Imovel
from func.calcular_porcentagem_eco import Calcular_Porcentagem_Eco
from func.lista_registros_data_decrescente import Lista_Registros_Data_Decrescente
from func.consumo_medio_imovel import Consumo_Medio_Imovel
from func.calcular_custo_kwh import Calcular_Custo_Kwh
from func.buscar_imovel_id import Buscar_Imovel_Id
import func.formatacao_textos as texto

def Relatorio():
    texto.titulo("Relatorio Consolidado",55)
    print(f"Quantidade de Imoveis - {len(imoveis)}")
    print(f"Quantidade de Registros - {len(registros)}")
    #aumento queda estavel e zero
    texto.paragrafo("= Situações =",55)

    if len(imoveis) == 0 :
        print("Nenhum imovel para relatorio encontrado, tente novamente")
        return

    imv_maior_consumo = ()
    imv_menor_consumo = ()
    imv_zero_consumo = []
    imv_acima_meta = []
    for imovel in imoveis:
        media_consumo = Consumo_Medio_Imovel(imovel["id"])
        imovel_consumo = (imovel,media_consumo)
        if media_consumo > imovel["meta_kwh"]: imv_acima_meta.append(imovel)
        if imovel_consumo[1] == 0 : imv_zero_consumo.append(imovel_consumo[0])
        else:
            try:
                if imovel_consumo[1] > imv_maior_consumo[1]: imv_maior_consumo = imovel_consumo
                if imovel_consumo[1] < imv_menor_consumo[1]: imv_menor_consumo = imovel_consumo
            except:
                imv_maior_consumo = imovel_consumo
                imv_menor_consumo = imovel_consumo

        print("="*55)
        print(f"|{f"{imovel["nome"]} - media {media_consumo:.1f} kwh": ^53}|")
        print(f"|{'':-^53}|")

        registros_imovel = Lista_Registros_Data_Decrescente(Bucar_Registros_Imovel(imovel["id"]))

        if len(registros_imovel) < 2 :
            print(f"|{'Imovel sem registros suficientes para comparação':^53}|")
            print(f"|{'':.^53}|")
        else:
            antes_rg = registros_imovel[1]
            agora_rg = registros_imovel[0]

            percentual_antes_rg = Calcular_Porcentagem_Eco(imovel["meta_kwh"],antes_rg["kwh"])
            percentual_agora_rg = Calcular_Porcentagem_Eco(imovel["meta_kwh"],agora_rg["kwh"])

            percentual_antes_agora_rg = Calcular_Porcentagem_Eco(antes_rg["kwh"],agora_rg["kwh"])

            print(f"|{f' antes | id:{antes_rg["id"]} - data:{antes_rg["data"]} - consumo:{antes_rg["kwh"]} - {percentual_antes_rg:.1f}%':<53}|")
            print(f"|{f' agora | id:{agora_rg["id"]} - data:{agora_rg["data"]} - consumo:{agora_rg["kwh"]} - {percentual_agora_rg:.1f}%':<53}|")

            print(f"|{'':.^53}|")

            if antes_rg["kwh"] == 0 or agora_rg["kwh"] == 0: print(f"|{f'Alerta de consumo zero':^53}|")
            elif percentual_antes_agora_rg == 0: print(f"|{f'Estavel não houve mudança no uso':^53}|")
            elif percentual_antes_agora_rg < 0: print(f"|{f'REDUÇÃO de {percentual_antes_agora_rg * -1 :.2f}% do consumo passado':^53}|")
            elif percentual_antes_agora_rg > 0: print(f"|{f'AUMENTO de {percentual_antes_agora_rg :.2f}% do consumo passado':^53}|")

            print(f"|{'':.^53}|")

        media_custo = Calcular_Custo_Kwh(media_consumo)
        print(f"|{f'Custo medio total R${media_custo:.2f}':^53}|")

        print(f"={'':=^53}=")

    try:
        texto.paragrafo("= Imovel de Maior consumo =",55)
        print(f"{f'id:{imv_maior_consumo[0]["id"]}    {imv_maior_consumo[0]["nome"]}  tipo:{imv_maior_consumo[0]["tipo"]}  media:{imv_maior_consumo[1]:.1f} kwh':<53}")
        print(f"{'':.^55}")
    except:
        print("Imovel de maior consumo não detectado")
    try:
        texto.paragrafo("= Imovel de Menor consumo =",55)
        print(f"{f'id:{imv_menor_consumo[0]["id"]}    {imv_menor_consumo[0]["nome"]}  tipo:{imv_menor_consumo[0]["tipo"]}  media:{imv_menor_consumo[1]:.1f} kwh':<53}")
        print(f"{'':.^55}")
    except:
        print("Imovel de menor consumo não detectado")

    texto.paragrafo("= Imoveis com consumo zero =",55)
    for imovel in imv_zero_consumo:
        print(f"{f'id:{imovel["id"]}    {imovel["nome"]}  tipo:{imovel["tipo"]}  meta:{imovel["meta_kwh"]:.1f} kwh':<53}")
        print(f"{'':.^55}")

    texto.paragrafo(f"= Porcentagem de Imoveis acima da meta - {(len(imv_acima_meta)/len(imoveis)*100):.0f}% =",55)