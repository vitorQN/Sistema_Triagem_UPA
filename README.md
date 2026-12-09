
# Triagem por classificação de risco na UPA de Cruz das Almas

Projeto didático de Algoritmos e Programação (UFRB/CETEC, 2026.2), de Vitor de
Queiroz Nunes e Bryan Lucas Santos Goncalves.

## Descrição

Simula a organização de uma fila de atendimento por classificação de risco. A
classificação mais grave é chamada primeiro e, entre pessoas da mesma
classificação, vale a ordem de chegada. O programa também alerta quando alguém
na fila ultrapassa o tempo máximo indicado para sua categoria.

Esta é uma simulação educativa, não uma ferramenta clínica e não substitui a
avaliação de profissionais de saúde. Os dados fictícios não contêm nomes ou
queixas clínicas. Como os arquivos não informam duração dos atendimentos, a
simulação não estima o tempo de consulta.

## Arquivos e organização

- `project.py`: menu principal; permite avançar o horário simulado, consultar
  filas e alertas e chamar a próxima senha.
- `dados/leitura_dados.py`: leitura de CSV separado por ponto e vírgula; campos
  vazios são representados por `None`.
- `dados/tempos_maximos.py`: valida e carrega as prioridades e os limites de
  espera.
- `dados/fila_triagem.py`: criação e operação das filas FIFO, uma `deque` por
  classificação.
- `dados/alertas.py`: verificação dos limites de espera.
- `dados/horarios.py`: validação e conversão de horários para minutos.
- `dados/03_triagem_upa/tempos_maximos.csv`: categorias e tempos máximos
  informados pelo painel da UPA.
- `dados/03_triagem_upa/chegadas_ficticio.csv`: 140 chegadas fictícias para
  simulação.

Os CSVs são carregados pelo caminho relativo ao programa, então a execução não
depende do diretório atual do terminal.

## Como executar

```text
python project.py
```

Escolha a opção de consulta ou chamada e informe um horário simulado no formato
`HH:MM`. O relógio só pode avançar. As chegadas até aquele horário entram nas
filas; as chegadas posteriores permanecem pendentes. A chamada remove a primeira
senha da categoria de maior prioridade disponível.

## Testes

```text
python -m pip install -r requirements.txt
python -m pytest -q
```

## Decisões de projeto

Uma lista mantém os registros lidos dos arquivos, dicionários relacionam cada
classificação à sua prioridade e limite, e uma fila FIFO (`deque`) por categoria
preserva a ordem de chegada sem perder a prioridade clínica informada no CSV.
Campos obrigatórios vazios nos registros de chegada são ignorados com aviso;
campos vazios na tabela de limites, horários e classificações inválidas são
reportados explicitamente.

## Declaração de uso de IA

Foi utilizado um assistente de IA para apoiar a implementação e a elaboração
dos testes. O código e o comportamento devem ser revisados pelos autores.