
def formata_resposta(formatacao):

    print("Senha || Chegada || Atendimento ||    Atraso")
    print("===============================================")
    for item in formatacao:
        print(f"{item[0]}  ||  {item[1]}  ||    {item[2]}    ||  {item[3]}")
    print("===============================================")