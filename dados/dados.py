#Area para Guardar Dados


#Os dados iniciais pra gente testar as funcionalidades
#importar as variaveis que for usar (imoveis, registros) envez de arquivo completo

#Modelos - caso necessario
#{"id":(indentificador),"nome":"nome imovel","tipo":"(residencial,comercial ou industrial)","meta_kwh":200}
#{"id":(indentificado),"id_imovel":2,"mes":"2026-01","kwh":180}

#Os id dos novos valores vao ser o id do ultimo valor + 1

imoveis = [
    {
        "id": 0,
        "nome": "Casa Grande na Praia",
        "tipo": "residencial",
        "meta_kwh": 250
    },
    {
        "id": 1,
        "nome": "Comercio Ze das Tapioca",
        "tipo": "comercial",
        "meta_kwh": 145
    },
    {
        "id": 2,
        "nome": "Fabrica de Chapeu",
        "tipo": "industrial",
        "meta_kwh": 220
    },
    {
        "id": 3,
        "nome": "Casa do Joaquin",
        "tipo": "residencial",
        "meta_kwh": 300
    },
    {
        "id": 4,
        "nome": "Fabrica de chocolate",
        "tipo": "insdustrial",
        "meta_kwh": 310
    }
]

registros = [
    {
        "id": 0,
        "id_imovel": 0,
        "data": "2026-07",
        "kwh": 230
    },
    {
        "id": 1,
        "id_imovel": 0,
        "data": "2026-08",
        "kwh": 260
    },
    {
        "id": 2,
        "id_imovel": 0,
        "data": "2026-09",
        "kwh": 130
    },
    {
        "id": 3,
        "id_imovel": 0,
        "data": "2026-10",
        "kwh": 0
    },
    {
        "id": 4,
        "id_imovel": 1,
        "data": "2026-07",
        "kwh": 150
    },
    {
        "id": 5,
        "id_imovel": 1,
        "data": "2026-08",
        "kwh": 215
    },
    {
        "id": 6,
        "id_imovel": 1,
        "data": "2026-09",
        "kwh": 190
    },
    {
        "id": 7,
        "id_imovel": 1,
        "data": "2026-10",
        "kwh": 190
    },
    {
        "id": 8,
        "id_imovel": 2,
        "data": "2026-07",
        "kwh": 0
    },
    {
        "id": 9,
        "id_imovel": 2,
        "data": "2026-08",
        "kwh": 145
    },
    {
        "id": 10,
        "id_imovel": 2,
        "data": "2026-09",
        "kwh": 210
    },
    {
        "id": 11,
        "id_imovel": 2,
        "data": "2026-10",
        "kwh": 180
    },
    {
        "id": 12,
        "id_imovel": 4,
        "data": "2026-07",
        "kwh": 312
    },
    {
        "id": 13,
        "id_imovel": 4,
        "data": "2026-08",
        "kwh": 345
    },
    {
        "id": 14,
        "id_imovel": 4,
        "data": "2026-09",
        "kwh": 210
    },
    {
        "id": 15,
        "id_imovel": 4,
        "data": "2026-10",
        "kwh": 280
    }
]