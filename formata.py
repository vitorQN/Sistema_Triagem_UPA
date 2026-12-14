
def formata_resposta(formatacao):

    print("Senha || Chegada || Atendimento ||    Atraso")
    print("===============================================")

    if formatacao == []:
        print("          Não houve atendimentos           ")
    else:
        for item in formatacao:
            print(f"{item[0]}  ||  {item[1]}  ||    {item[2]}    ||  {item[3]}")
            
    print("===============================================")

    