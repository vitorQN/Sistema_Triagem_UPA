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
        else:
            print(f"Classificação desconhecida: Senha:{classificacao.get('senha')}")

    return emergencia, urgencia, pouco_urgente, nao_urgente

def primeiro_item(fila):

    if fila == deque():
        return None
    
    return fila[0]


def main() :
   
    geral=ler_dados(PASTA_DADOS / "chegadas_casos_atipicos.csv")

    emergencia, urgencia, pouco_urgente, nao_urgente = enfileirar(geral)

    formatacao=[]

    for cont in range(0, 1440, 10):
        temp=desconverter(cont)

        if emergencia != deque() and checar_tempo(emergencia[0][0],temp)>=0:
            item = primeiro_item(emergencia)
            formatacao.append([item[1],item[0], desconverter(cont), "Imediato"])
            emergencia.popleft()

        elif urgencia != deque() and checar_tempo(urgencia[0][0],temp)>=60:
            item = primeiro_item(urgencia)
            formatacao.append([item[1],item[0], desconverter(cont), "Com atraso"])
            urgencia.popleft()

        elif pouco_urgente != deque() and checar_tempo(pouco_urgente[0][0],temp)>=120:
            item = primeiro_item(pouco_urgente)
            formatacao.append([item[1],item[0], desconverter(cont), "Com atraso"])  
            pouco_urgente.popleft()

        elif nao_urgente != deque() and checar_tempo(nao_urgente[0][0],temp)>=240:
            item = primeiro_item(nao_urgente)
            formatacao.append([item[1],item[0], desconverter(cont), "Com atraso"])
            nao_urgente.popleft()

        elif urgencia != deque() and checar_tempo(urgencia[0][0],temp)>0:
            item = primeiro_item(urgencia)
            formatacao.append([item[1],item[0], desconverter(cont),  "Sem atraso"])
            urgencia.popleft()

        elif pouco_urgente != deque() and checar_tempo(pouco_urgente[0][0],temp)>0:
            item = primeiro_item(pouco_urgente)
            formatacao.append([item[1],item[0], desconverter(cont), "Sem atraso"])
            pouco_urgente.popleft()

        elif nao_urgente != deque() and checar_tempo(nao_urgente[0][0],temp)>0:
            item = primeiro_item(nao_urgente)
            formatacao.append([item[1],item[0], desconverter(cont), "Sem atraso"])  
            nao_urgente.popleft()


    formata_resposta(formatacao)

    print(f"Um total de {len(emergencia + urgencia + pouco_urgente + nao_urgente)} pacientes foram remanejados para o dia seguinte.")


if __name__ == "__main__":
    main()