def Formatar_Data_input():
    while True:
        try:
            mes_busca = int(input("Mes 1 a 12: "))
            ano_busca = int(input("Ano (ex:1999): "))
            if not mes_busca >= 1 or not mes_busca <= 12 or not len(str(ano_busca)) == 4 or not ano_busca > 0 :
                print("Data invalida, tente novamente")
                continue
            return ano_busca,mes_busca
        except Exception as e:
            print("Somente numeros permitidos",e)