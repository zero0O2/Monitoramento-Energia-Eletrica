from dados.dados import imoveis,registros
from func.calcular_custo_kwh import Calcular_Custo_Kwh
from func.consumo_medio_imovel import Consumo_Medio_Imovel
import func.formatacao_textos as texto

def Economia_Potencial():
    texto.titulo("Economia Potencial",55)

    imoveis_potencial = []

    if len(imoveis) == 0:
      print("Nenhum imovel encontrado")
      return

    for imovel in imoveis:
        media_kwh = Consumo_Medio_Imovel(imovel["id"])
        if media_kwh == 0: continue
        if media_kwh <= imovel["meta_kwh"]:
            porcentagem_economica = (imovel["meta_kwh"]-media_kwh)/imovel["meta_kwh"]*100
            imoveis_potencial.append([imovel,media_kwh,porcentagem_economica])

        for i in range(len(imoveis_potencial)):
            for j in range(i+1,len(imoveis_potencial)):
                if imoveis_potencial[i][2] < imoveis_potencial[j][2]:
                    imoveis_potencial[i],imoveis_potencial[j] = imoveis_potencial[j],imoveis_potencial[i]
    #display dos dados

    print(f"{"":=<25}{"":=^15}{"":=^15}{"":=^15}{"":=^15}")
    print(f"|{"imovel":24}|{"economia":^14}|{"meta":^13}|{"media consumo":^14}|{"valor economia":^14}|")
    print(f"{"":=<25}{"":=^15}{"":=^15}{"":=^15}{"":=^15}")

    for imovel,media_kwh,porcentagem_economica in imoveis_potencial:
        try:
            #nao to fazendo verificação se volta 0 porque os valores enviados sao subtraidos um com o outro
            media_custo_imovel = Calcular_Custo_Kwh(media_kwh)
            meta_custo_imovel = Calcular_Custo_Kwh(imovel["meta_kwh"])
            #if media_custo_imovel <= 0 : continue #descomentar se valores 0 tiver quebrando o codigo
        except Exception as e:
            print("Erro ao calcular custos",e)

        print(f"|{imovel["nome"]:<24}|{f"{porcentagem_economica:.2f}%":^14}|{f"{imovel["meta_kwh"]} kwh":^13}|{f"{media_kwh:.1f} kwh":^14}|{f"R${(meta_custo_imovel - media_custo_imovel):.2f}":^14}|")
        print(f"|{"":-<24}+{"":-^14}+{"":-^13}+{"":-^14}+{"":-^14}|")

    

        


    
        
