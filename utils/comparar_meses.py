from dados.dados import imoveis
from func.bucar_registros_imovel import Bucar_Registros_Imovel
from func.calcular_porcentagem_eco import Calcular_Porcentagem_Eco
from func.lista_registros_data_decrescente import Lista_Registros_Data_Decrescente
from func.calcular_custo_kwh import Calcular_Custo_Kwh
import func.formatacao_textos as texto

def Comparar_Meses():
  texto.titulo("Comparar Meses",55)
  if len(imoveis) == 0: print("Nenhum imovel encontrado")

  for imovel in imoveis:
    registros_imovel = Lista_Registros_Data_Decrescente(Bucar_Registros_Imovel(imovel["id"]))

    print(f"{f"":=^55}")
    print(f"|{f"{imovel["nome"]} - {imovel["meta_kwh"]}":^53}|")
    print(f"|{f"-- {len(registros_imovel)} registros --":^53}|")
    print(f"{f"":=^55}")

    for i in range(len(registros_imovel)-1,-1,-1):
      registro = registros_imovel[i]
      custo_registro = Calcular_Custo_Kwh(registro["kwh"])

      if i == 0 :
        print(f"|{f"Em {registro["data"]} teve consumo de {registro["kwh"]} kwh - R${custo_registro:.2f}":^53}|")
        print(f"{f"":=^55}")
        continue

      registro_proximo = registros_imovel[i-1]

      porcentagem_economica = Calcular_Porcentagem_Eco(registro["kwh"],registro_proximo["kwh"])
      msg = ""
      if registro["kwh"] == 0 or registro_proximo["kwh"] == 0 : msg = f" sem modelo de comparação "
      if porcentagem_economica == 0 and not (registro["kwh"] == 0 or registro_proximo["kwh"] == 0): msg = f" estavel, não houve mundanças "
      if porcentagem_economica > 0 : msg = f" aumento de {porcentagem_economica:.1f}% "
      if porcentagem_economica < 0 : msg = f" economia de {porcentagem_economica * -1:.1f}% "

      print(f"|{f"Em {registro["data"]} teve consumo de {registro["kwh"]} kwh - R${custo_registro:.2f}":^53}|")
      print(f"|{f"":^53}|")
      print(f"|{msg:-^53}|")
      print(f"|{f"":^53}|")
    print("")