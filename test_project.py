from dados.leitura_dados import ler_dados
from checar_tempo import *
from formata import formata_resposta
from project import enfileirar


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


def test_enfileirar_distribui_registros_por_classificacao():
    geral = [
        {"classificacao": "Urgencia", "horario_chegada": "09:00", "senha": "A01"},
        {"classificacao": "Emergencia", "horario_chegada": "09:10", "senha": "A02"},
        {"classificacao": "Urgencia", "horario_chegada": "09:20", "senha": "A03"},
    ]

    emergencia, urgencia, pouco_urgente, nao_urgente = enfileirar(geral)

    assert list(emergencia) == [["09:10", "A02"]]
    assert list(urgencia) == [["09:00", "A01"], ["09:20", "A03"]]
    assert list(pouco_urgente) == []
    assert list(nao_urgente) == []


def test_enfileirar_ignora_classificacao_desconhecida():
    geral = [
        {"classificacao": "Outra", "horario_chegada": "09:00", "senha": "A01"}
    ]

    filas = enfileirar(geral)

    for fila in filas:
        assert len(fila) == 0


def test_enfileirar_com_lista_vazia():
    
    filas = enfileirar([])

    assert len(filas) == 4
    for fila in filas:
            assert len(fila) == 0



def test_formata_resposta_imprime_atendimento(capsys):
    dados = [["A01", "09:15", "09:30", "Sem atraso"]]

    formata_resposta(dados)
    saida = capsys.readouterr().out

    assert "A01  ||  09:15  ||    09:30    ||  Sem atraso" in saida


def test_formata_resposta_imprime_sem_atendimentos(capsys):
    dados = []

    formata_resposta(dados)
    saida = capsys.readouterr().out

    assert "          Não houve atendimentos           " in saida