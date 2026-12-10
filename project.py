from pathlib import Path
from dados.leitura_dados import ler_dados, Registro
from checar_tempo import *
from formata import formata_resposta

PASTA_DADOS = Path(__file__).resolve().parent / "dados" / "03_triagem_upa"




def main() :
   
    geral=ler_dados(PASTA_DADOS / "chegadas_ficticio.csv")

    emergencia=[]
    urgencia=[]
    pouco_urgente=[]
    nao_urgente=[]

    formatacao=[]

    def classificacao (geral):
         
        for classificacao in geral:
                prioridade = classificacao.get("classificacao")
                if prioridade == "Emergencia":
                        emergencia.append([classificacao.get("horario_chegada"), classificacao.get("senha")])
                elif prioridade == "Urgencia":
                        urgencia.append([classificacao.get("horario_chegada"), classificacao.get("senha")])
                elif prioridade == "Pouco urgente":
                        pouco_urgente.append([classificacao.get("horario_chegada"), classificacao.get("senha")])
                elif prioridade == "Nao urgente":
                        nao_urgente.append([classificacao.get("horario_chegada"), classificacao.get("senha")])

    classificacao(geral)

    for cont in range(0, 1440, 10):
        temp=desconverter(cont)
        if emergencia != [] and checar_tempo(emergencia[0][0],temp)>=0:
            formatacao.append([emergencia[0][1],emergencia[0][0], desconverter(cont), "Imediato"])
            emergencia.pop(0)

        elif urgencia != [] and checar_tempo(urgencia[0][0],temp)>=60:
            formatacao.append([urgencia[0][1],urgencia[0][0], desconverter(cont), "Com atraso"])
            urgencia.pop(0)

        elif pouco_urgente != [] and checar_tempo(pouco_urgente[0][0],temp)>=120:
            formatacao.append([pouco_urgente[0][1],pouco_urgente[0][0], desconverter(cont), "Com atraso"])  
            pouco_urgente.pop(0)

        elif nao_urgente != [] and checar_tempo(nao_urgente[0][0],temp)>=240:
            formatacao.append([nao_urgente[0][1],nao_urgente[0][0], desconverter(cont), "Com atraso"])
            nao_urgente.pop(0)

        elif urgencia != [] and checar_tempo(urgencia[0][0],temp)>0:
            formatacao.append([urgencia[0][1],urgencia[0][0], desconverter(cont),  "Sem atraso"])
            urgencia.pop(0)

        elif pouco_urgente != [] and checar_tempo(pouco_urgente[0][0],temp)>0:
            formatacao.append([pouco_urgente[0][1],pouco_urgente[0][0], desconverter(cont), "Sem atraso"])
            pouco_urgente.pop(0)

        elif nao_urgente != [] and checar_tempo(nao_urgente[0][0],temp)>0:
            formatacao.append([nao_urgente[0][1],nao_urgente[0][0], desconverter(cont), "Sem atraso"])  
            nao_urgente.pop(0)

    formata_resposta(formatacao)



if __name__ == "__main__":
    main()