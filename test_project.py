from dados.leitura_dados import ler_dados
from checar_tempo import *


def test_ler_dados_le_csv_e_limpa_valores(tmp_path):
    arquivo = tmp_path / "chegadas.csv"
    arquivo.write_text(
        "senha; classificacao ;horario_chegada\n"
        "A01; Emergencia ; 09:15 \n"
        "A02;Urgencia;\n",
        encoding="utf-8",
    )

    resultado = ler_dados(arquivo)

    assert resultado == [
        {"senha": "A01", "classificacao": "Emergencia", "horario_chegada": "09:15"},
        {"senha": "A02", "classificacao": "Urgencia", "horario_chegada": None},
    ]


def test_ler_dados_rejeita_campos_extras(tmp_path, capsys):
    arquivo = tmp_path / "invalido.csv"
    arquivo.write_text(
        "senha;classificacao\nA01;Emergencia;extra\n",
        encoding="utf-8",
    )

    resultado = ler_dados(arquivo)

    assert resultado == []
    assert "campos extras" in capsys.readouterr().out




def test_checar_tempo_calcula_diferenca_em_minutos():
    resultado = checar_tempo("09:00", "10:00")

    assert resultado == 60

def test_converter_transforma_horario_em_minutos():
    assert converter("09:15") == 555


def test_desconverter_transforma_minutos_em_horario():
    assert desconverter(555) == "09:15"