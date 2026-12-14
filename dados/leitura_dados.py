import csv
from pathlib import Path

Registro = dict[str, str | None]


def ler_dados(arquivo: str | Path) -> list[Registro]:
    
    with open(arquivo, encoding="utf-8-sig", newline="") as arq:
        leitor = csv.DictReader(arq, delimiter=";")
        
        if leitor.fieldnames == None:
            print(f"O arquivo {arquivo} não possui cabeçalho.")
            return []

        cabecalhos = []
        for campo in leitor.fieldnames:
            campo = campo.strip()
            if campo != None and campo != "":
                cabecalhos.append(campo)

        if len(cabecalhos) != len(leitor.fieldnames) or len(set(cabecalhos)) != len(cabecalhos):
            print(f"O arquivo {arquivo} possui cabeçalhos vazios ou duplicados.")
            return []
        leitor.fieldnames = cabecalhos

        registros: list[Registro] = []
        numero_linha = 2
        
        for linha in leitor:
            if None in linha:
                print(f"O arquivo {arquivo}, linha {numero_linha}, possui campos extras.")
                return []
            
            registro: Registro = {}

            for campo in cabecalhos:
                valor = linha.get(campo)
                if valor != None:
                    valor = valor.strip()

                if valor != None and valor != "":
                    registro[campo] = valor


            if len(registro) == len(cabecalhos):
                registros.append(registro)
                
            numero_linha += 1

    return registros
