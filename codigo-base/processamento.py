def validar_grupo(texto):
    texto_strip = texto.strip()
    if texto_strip == "":
        return None, "O texto está vazio"
    try:
        tamanho = int(texto_strip)
    except ValueError:
        return None, "Digite um número"
    if tamanho < 1 or tamanho > 8:
        return None, "Deve possuir de 1 a 8 pessoas"
    return tamanho, None


def filtrar_oficinas(oficinas, tamanho):
    oficinas_disponiveis = []
    for oficina in oficinas:
        if oficina["aberta"] and oficina["vagas"] >= tamanho:
            oficinas_disponiveis.append(oficina)
    return oficinas_disponiveis



# 4. Explique uma decisão. Complete os comentários abaixo.
# Trecho que decide a inclusão:
#if oficina["aberta"] and oficina["vagas"] >= tamanho:
# Robótica e Cinema para um grupo de 4 pessoas:
#Pois cinema está com o valor "aberto" como false
# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
#vaga_sobrando = oficina["vagas"] - tamanho
#if oficina["aberta"] and vaga_sobrando < 1
#apareceria apenas fotografia
