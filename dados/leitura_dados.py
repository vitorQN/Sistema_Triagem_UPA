import csv
import sys

def ler_dados(arquivo):

    with open(arquivo, encoding="utf-8") as arq:
      next(arq)                      
      for linha in arq:
          campos = linha.strip().split(";")
          print(campos)
