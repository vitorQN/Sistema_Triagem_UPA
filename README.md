# Triagem por classificação de risco na UPA de Cruz das Almas

Projeto didático da disciplina de Algoritmos e Programação da UFRB/CETEC,
desenvolvido por Vitor de Queiroz Nunes e Bryan Lucas Santos Gonçalves.

## Sobre o projeto

O programa simula a organização do atendimento por classificação de risco
na UPA de Cruz das Almas. O objetivo é aplicar estruturas de dados, leitura de
arquivos CSV, conversão de horários e registros de atendimento em um exemplo
prático.

A simulação cria uma fila separada para cada classificação e, a cada intervalo
de 10 minutos entre `00:00` e `23:50`, chama um paciente já disponível. A
prioridade é Emergência, seguida de Urgência, Pouco urgente e Não urgente.
Dentro da mesma classificação, a senha mais antiga é atendida primeiro.

Não é uma ferramenta clínica. Os dados de chegadas são fictícios e não contêm
nomes, queixas ou informações pessoais. O programa não representa profissionais,
consultórios, duração real de consultas ou capacidade operacional da unidade.

## Resultado da simulação

O programa percorre o dia em horários discretos de 10 minutos e imprime uma
tabela com:

- senha;
- horário de chegada;
- horário simulado do atendimento;
- situação em relação ao tempo máximo.

Os possíveis resultados são:

| Resultado | Significado no programa |
|---|---|
| `Imediato` | Paciente de Emergência atendido assim que disponível |
| `Sem atraso` | Tempo de espera positivo, dentro do limite da categoria |
| `Com atraso` | Tempo de espera chegou ou ultrapassou o limite da categoria |

No momento da implementação atual, o horário de atendimento é arredondado para
o próximo ponto de 10 minutos. Por isso, uma chegada às `00:29`, por exemplo,
pode ser atendida às `00:30`.

## Dados

### `dados/03_triagem_upa/chegadas_ficticio.csv`

Contém 140 registros fictícios de uma única simulação diária. Cada registro
possui:

| Campo | Descrição |
|---|---|
| `horario_chegada` | Horário fictício no formato `HH:MM` |
| `senha` | Identificador fictício da chegada |
| `classificacao` | Emergencia, Urgencia, Pouco urgente ou Nao urgente |

### `dados/03_triagem_upa/tempos_maximos.csv`

Contém a prioridade e o tempo máximo de espera informado pelo painel citado
pela fonte do tema:

| Prioridade | Classificação | Tempo máximo |
|---|---|---:|
| 1 | Emergencia | 0 minutos |
| 2 | Urgencia | 60 minutos |
| 3 | Pouco urgente | 120 minutos |
| 4 | Nao urgente | 240 minutos |

### Contexto dos dados

Os arquivos estão em [`dados/03_triagem_upa/`](dados/03_triagem_upa/) e usam
texto codificado em UTF-8 com campos separados por ponto e vírgula. A explicação
completa do tema e suas fontes está em
[`LEIA-ME.txt`](dados/03_triagem_upa/LEIA-ME.txt).

## Estrutura do código

- [`project.py`](project.py): fluxo principal da simulação. Lê as chegadas,
  separa as pessoas por classificação e percorre o dia em intervalos de 10
  minutos.
- [`checar_tempo.py`](checar_tempo.py): converte horários para minutos,
  calcula diferenças e realiza a conversão inversa.
- [`formata.py`](formata.py): formata e imprime a tabela de atendimentos.
- [`dados/leitura_dados.py`](dados/leitura_dados.py): abre arquivos CSV,
  normaliza cabeçalhos e valores e retorna uma lista de registros.
- [`test_project.py`](test_project.py): testes de leitura, conversão,
  formatação e tratamento de campos extras.
- [`dados/03_triagem_upa/tempos_maximos.csv`](dados/03_triagem_upa/tempos_maximos.csv):
  limites de espera das categorias.
- [`dados/03_triagem_upa/chegadas_ficticio.csv`](dados/03_triagem_upa/chegadas_ficticio.csv):
  chegadas usadas pela simulação.

## Funcionamento

1. `project.py` calcula o caminho dos arquivos a partir do próprio diretório,
   portanto não depende da pasta atual usada no terminal.
2. `ler_dados` lê o CSV com o separador `;`, remove espaços dos valores e
   transforma campos vazios em `None`.
3. Os registros são distribuídos em quatro listas, uma por classificação.
4. Para cada ponto de 10 minutos, o programa verifica a fila mais prioritária:
   - Emergência com pessoa já chegada é atendida imediatamente.
   - Urgência é atendida quando chega ou quando ultrapassa 60 minutos.
   - Pouco urgente é atendida quando chega ou quando ultrapassa 120 minutos.
   - Não urgente é atendida quando chega ou quando ultrapassa 240 minutos.
5. A pessoa atendida é retirada da frente da lista. Assim, mantém-se a ordem
   de chegada dentro de cada classificação.

As quatro filas são listas comuns do Python. O programa não usa `deque`, apesar
de a documentação geral do tema sugerir esse tipo de fila.

## Como executar

É necessário ter Python instalado. A execução mais direta, a partir da raiz do
projeto, é:

```powershell
python project.py
```

Caso o Python esteja configurado dentro de um ambiente virtual deste projeto:

```powershell
.venv\Scripts\python.exe project.py
```

Também é possível executar o programa sem a saída anterior usando:

```powershell
python -m project
```

O programa não solicita dados interativamente: ele lê os CSVs e imprime toda a
simulação automaticamente.

## Instalação e testes

Instale a dependência de testes a partir da raiz do projeto:

```powershell
python -m pip install -r requirements.txt
python -m pytest -q
```

Com o ambiente virtual já criado neste projeto:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest -q
```

O `requirements.txt` inclui pytest e pathlib. A biblioteca `pathlib` já faz parte
da instalação padrão do Python moderno, mas é mantida no arquivo do projeto
para registrar a configuração original.

## Limitações conhecidas

- Não considera chegadas reais em todos os horários, somente os marcos de
  10 minutos.
- Não considera tempo de consulta nem ociosidade dos profissionais.
- Não garante atendimento de todos os registros no final do período exibido,
  pois a simulação termina às `23:50`.
- A classificação e o limite real devem ser validados por profissionais de
  saúde; esta simulação não é uma recomendação clínica.
- Os nomes dos campos e das classificações são escritos sem acento nos arquivos
  de dados por consistência com o arquivo-fonte.

## Autoria e uso educacional

Este repositório foi criado para fins educacionais no contexto da disciplina
de Algoritmos e Programação da UFRB/CETEC, turma de 2026.2.

O projeto pode ser reutilizado para estudar filas, prioridade, leitura de CSV,
manipulação de horários e testes automatizados. Alterações devem preservar
explicitamente o caráter fictício e didático da simulação.
