import csv
import sys

import dados.leitura_dados as leitura_dados

def main ():

    leitura_dados.ler_dados("dados\\03_triagem_upa\\tempos_maximos.csv")

    leitura_dados.ler_dados("dados\\03_triagem_upa\\chegadas_ficticio.csv")



if __name__ == "__main__":
    main()