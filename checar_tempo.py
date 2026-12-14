def checar_tempo(tempo, tempo2):
    diferenca = converter(tempo2) - converter(tempo)
    return diferenca


def converter(horas):

    horario=horas.split(":")
    hora=int(horario[0])*60
    minutos=int(horario[1])+hora

    return minutos

def desconverter(cont):
    hora=cont//60
    if hora<10:
        hora="0"+str(hora)
    elif hora==0:
        hora="00"
    minutos=cont%60
    if minutos==0:
        minutos="00"
    elif minutos<10:
        minutos="0"+str(minutos)
    return f"{hora}:{minutos}"