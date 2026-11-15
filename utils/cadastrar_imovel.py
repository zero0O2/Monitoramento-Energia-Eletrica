from dados.dados import imoveis
from dados.variaveis import tipos_imoveis
import func.formatacao_textos as texto

#apenas testando como funcionalidade o sistema de funcoes externas
def Cadastrar_Imovel():
    texto.titulo("Cadastro de Imoveis",45)
    
    nome = input("digite o nome do imovel: ")

    for tipo in tipos_imoveis:
        print(f"{f'{tipo} {" "+tipos_imoveis[tipo]:->20}':^45}")

    while True:
        tipo = input("digite o tipo do imovel: ")
        if tipo not in tipos_imoveis:
            print("escolhe entre as opções de número acima")
            continue
        tipo = tipos_imoveis[tipo]
        break

    while True:
        meta_kwh = int(input("digite o quanto você quer em consumo: "))
        if meta_kwh < 0:
            print("insira um valor valido.")
            continue
        break

    if len(imoveis) > 0:
        id = imoveis[-1]["id"] + 1
    else: id = 0

    newImovel = {
        "id": id,
        'nome': nome,
        "tipo": tipo,
        "meta_kwh": meta_kwh
    }
    imoveis.append(newImovel)
    print(imoveis)
