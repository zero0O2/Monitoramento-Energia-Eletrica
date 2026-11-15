#Arquivo de variaveis contem variaveis utilizadas em mais de um arquivo ou configurações de algo

#pra usar a tabela ja fiz uma funcao dentro de func.calcular_custo_kwh
#nome da funcao Calcular_Custo_Kwh
#ela recebe apenas o valor em kwh (ex:230) e ja retorna o valor gasto,ta um pouco confuso mas funciona

tabela_consumo = [
    [(0,100),0.6],
    [(101,200),0.8],
    [(201,300),1.0],
    [(301,"x"),1.3]
]

tipos_imoveis = {"1":"residencial","2":"comercial","3":"industrial"}