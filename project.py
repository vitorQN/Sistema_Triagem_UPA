from pathlib import Path
from dados.leitura_dados import ler_dados, Registro
from funcao import *
PASTA_DADOS = Path(__file__).resolve().parent / "dados" / "03_triagem_upa"




def main() -> None:
   
    
        
        
    geral=ler_dados(PASTA_DADOS / "chegadas_ficticio.csv")

    emergencia=[]
    urgencia=[]
    pouco_urgente=[]
    nao_urgente=[]



    for classificacao in geral:
       prioridade=classificacao.get("classificacao")
       if prioridade =="Emergencia":
              emergencia.append([classificacao.get("horario_chegada"), classificacao.get("senha")])
       elif prioridade =="Urgencia":
              urgencia.append([classificacao.get("horario_chegada"), classificacao.get("senha")])
       elif prioridade =="Pouco urgente":
              pouco_urgente.append([classificacao.get("horario_chegada"), classificacao.get("senha")])
       elif prioridade =="Nao urgente":
              nao_urgente.append([classificacao.get("horario_chegada"), classificacao.get("senha")])


    for cont in range(0, 1440, 30):
        temp=desconverter(cont)
        if emergencia != [] and checar_tempo(emergencia[0][0],temp)>=0:
            print("O paciente com a senha",emergencia[0][1],"que chegou em",emergencia[0][0],"foi atendido no horário",desconverter(cont),"atendimento imediato.")
            emergencia.pop(0)

        elif urgencia != [] and checar_tempo(urgencia[0][0],temp)>=60:
            print("O paciente com a senha",urgencia[0][1],"que chegou em",urgencia[0][0],"foi atendido no horário",desconverter(cont),"com atraso.")
            urgencia.pop(0)

        elif pouco_urgente != [] and checar_tempo(pouco_urgente[0][0],temp)>=120:
            print("O paciente com a senha",pouco_urgente[0][1],"que chegou em",pouco_urgente[0][0],"foi atendido no horário",desconverter(cont),"com atraso.")
            pouco_urgente.pop(0)

        elif nao_urgente != [] and checar_tempo(nao_urgente[0][0],temp)>=240:
            print("O paciente com a senha",nao_urgente[0][1],"que chegou em",nao_urgente[0][0],"foi atendido no horário",desconverter(cont),"com atraso.")
            nao_urgente.pop(0)

        elif urgencia != [] and checar_tempo(urgencia[0][0],temp)>0:
            print("O paciente com a senha",urgencia[0][1],"que chegou em",urgencia[0][0],"foi atendido no horário",desconverter(cont),"sem atraso.")
            urgencia.pop(0)

        elif pouco_urgente != [] and checar_tempo(pouco_urgente[0][0],temp)>0:
            print("O paciente com a senha",pouco_urgente[0][1],"que chegou em",pouco_urgente[0][0],"foi atendido no horário",desconverter(cont),"sem atraso.")
            pouco_urgente.pop(0)

        elif nao_urgente != [] and checar_tempo(nao_urgente[0][0],temp)>0:
            print("O paciente com a senha",nao_urgente[0][1],"que chegou em",nao_urgente[0][0],"foi atendido no horário",desconverter(cont),"sem atraso.")
            nao_urgente.pop(0)



if __name__ == "__main__":
    main()