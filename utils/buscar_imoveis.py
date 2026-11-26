from dados.dados import imoveis
import func.formatacao_textos as texto
def Buscar_Imoveis():
    texto.titulo("Buscar Imoveis",55)

    entradas = {
        "1":"Nome",
        "2":"id",
        "0":"sair"
    }

    print(f"{'Selecione uma das opções': ^45}\n")
    for entrada in entradas:
        print(f"{f'{entrada} 'f'{" "+entradas[entrada]:->20}': ^45}")
    print("")
    while True:
        #Pede a opção de busca pra pessoa
        while True:
            tipo_busca = input("\nSelecione a opção: ")
            if tipo_busca not in entradas:
                print("Entrada invalida,tente novamente")
                continue
            break

        if tipo_busca == "0" :
            print("bye")
            break

        #verificações de entradas
        imoveis_busca = [] # recebe todos os valores indetificados pela pesquisa,pode ter mais de 1 valor

        if tipo_busca == "1": #Buscar por Nome - pode
            pesquisa_nome = input("Digite o nome do imovel: ").lower().strip()
            for imovel in imoveis:
                if pesquisa_nome in imovel["nome"].lower():
                    imoveis_busca.append(imovel)

        if tipo_busca == "2": #Busca por id
            while True:
                try:
                    pesquisa_id = int(input("Digite o id do imovel: "))
                    for imovel in imoveis:
                        if pesquisa_id == imovel["id"]:
                            imoveis_busca.append(imovel)
                            break
                    break
                except Exception:
                    print("id innvalido, tente novamente\n")

        if len(imoveis_busca) == 0:
            print("Nenhum imovel encontrado")
            continue

        #Daqui pra baixo é o resultado de todas verificações (apos tudo ter dado certo)
        print(f"\n{f" Imoveis encontrados - {len(imoveis_busca)} ":-^45}\n")

        print(f"|=={f"====|=={"":=<25}==|{"":=^15}|{"":=^15}"}==|")
        print(f"|  {f"id  |  {"nome": <25}  |{"tipo": ^15}|{"meta_kwh": ^15}"}  |")
        print(f"|--{f"----|--{"":-<25}--|{"":-^15}|{"":-^15}"}--|")
        for imovel_busca in imoveis_busca:
            print(f"|  {f"{imovel_busca["id"]}  |  {imovel_busca["nome"]: <25}  |{imovel_busca["tipo"]: ^15}|{imovel_busca["meta_kwh"]: ^15}"}  |")
            print(f"|..{f"....|..{"":.<25}..|{"":.^15}|{"":.^15}"}..|")

    
        