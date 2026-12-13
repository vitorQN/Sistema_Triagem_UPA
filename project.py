from pathlib import Path
from collections import deque
from dados.leitura_dados import ler_dados
from checar_tempo import *
from formata import formata_resposta

PASTA_DADOS = Path(__file__).resolve().parent / "dados" / "03_triagem_upa"


def enfileirar(geral):
    emergencia = deque()
    urgencia = deque()
    pouco_urgente = deque()
    nao_urgente = deque()

    filas = {
        "Emergencia": emergencia,
        "Urgencia": urgencia,
        "Pouco urgente": pouco_urgente,
        "Nao urgente": nao_urgente,
    }

    for classificacao in geral:
        prioridade = classificacao.get("classificacao")
        if prioridade in filas:
            filas[prioridade].append(
                [classificacao.get("horario_chegada"), classificacao.get("senha")]
            )

    return emergencia, urgencia, pouco_urgente, nao_urgente



def main() :
   
    geral=ler_dados(PASTA_DADOS / "chegadas_ficticio.csv")

    emergencia, urgencia, pouco_urgente, nao_urgente = enfileirar(geral)

    formatacao=[]

    for cont in range(0, 1440, 10):
        temp=desconverter(cont)
        if emergencia != deque() and checar_tempo(emergencia[0][0],temp)>=0:
            formatacao.append([emergencia[0][1],emergencia[0][0], desconverter(cont), "Imediato"])
            emergencia.popleft()

        elif urgencia != deque() and checar_tempo(urgencia[0][0],temp)>=60:
            formatacao.append([urgencia[0][1],urgencia[0][0], desconverter(cont), "Com atraso"])
            urgencia.popleft()

        elif pouco_urgente != deque() and checar_tempo(pouco_urgente[0][0],temp)>=120:
            formatacao.append([pouco_urgente[0][1],pouco_urgente[0][0], desconverter(cont), "Com atraso"])  
            pouco_urgente.popleft()

        elif nao_urgente != deque() and checar_tempo(nao_urgente[0][0],temp)>=240:
            formatacao.append([nao_urgente[0][1],nao_urgente[0][0], desconverter(cont), "Com atraso"])
            nao_urgente.popleft()

        elif urgencia != deque() and checar_tempo(urgencia[0][0],temp)>0:
            formatacao.append([urgencia[0][1],urgencia[0][0], desconverter(cont),  "Sem atraso"])
            urgencia.popleft()

        elif pouco_urgente != deque() and checar_tempo(pouco_urgente[0][0],temp)>0:
            formatacao.append([pouco_urgente[0][1],pouco_urgente[0][0], desconverter(cont), "Sem atraso"])
            pouco_urgente.popleft()

        elif nao_urgente != deque() and checar_tempo(nao_urgente[0][0],temp)>0:
            formatacao.append([nao_urgente[0][1],nao_urgente[0][0], desconverter(cont), "Sem atraso"])  
            nao_urgente.popleft()

    formata_resposta(formatacao)



if __name__ == "__main__":
    main()