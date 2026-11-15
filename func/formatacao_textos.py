def titulo(text,tamanho = "null"):
    if tamanho == "null":
        tamanho = len(text)
        tamanho_text = 0
    else:
        tamanho_text = int((tamanho-len(text))/2)

    print("")
    print("="*tamanho)
    print(" "*tamanho_text+text+" "*tamanho_text)
    print("="*tamanho)
    print("")

def paragrafo(text,tamanho = 45):
    tamanho_text = int((tamanho-len(text))/2) 

    print("")
    print("-"*tamanho_text+f"{text}"+"-"*tamanho_text)
    print("")

