# Triagem por classificação de risco na UPA de Cruz das Almas
#### Autor(es): Vitor de Queiroz Nunes e Bryan Lucas Santos Gonçalves
#### Turma: Algoritmos e Programação — 2026.2 (terça e quinta)
#### Vídeo: [[link do vídeo de apresentação](https://drive.google.com/drive/folders/16A8GxzsJkFO51fzp-WpSL3GedvwUQTVH?usp=sharing)]

### Descrição
Este projeto é uma simulação didática da organização do atendimento em uma
Unidade de Pronto Atendimento (UPA) por classificação de risco. O problema
abordado é a ordem de atendimento: ela considera a prioridade da classificação,
e não apenas a ordem geral de chegada.

O programa lê um arquivo CSV com horários, senhas e classificações, distribui
os registros em uma fila para cada categoria e simula o atendimento ao longo
do dia, em intervalos de 10 minutos. A cada intervalo, verifica as categorias
da mais prioritária para a menos prioritária e imprime uma tabela com a senha,
o horário de chegada, o horário simulado do atendimento e a situação em relação
ao tempo máximo de espera.

Para executar, use Python a partir da pasta principal do projeto:

```powershell
python project.py
```

Para executar os testes automatizados:

```powershell
python -m pytest -q
```

Esta é uma simulação educacional, não uma ferramenta clínica. Ela não modela
consultas, profissionais, capacidade da unidade ou decisões reais de triagem.

### Arquivos
- `project.py`: fluxo principal; carrega as chegadas, chama `enfileirar` para
  montar as filas e executa a simulação.
- `checar_tempo.py`: converte horários para minutos, calcula diferenças e
  converte minutos de volta para o formato `HH:MM`.
- `formata.py`: imprime a tabela dos atendimentos simulados.
- `dados/leitura_dados.py`: lê arquivos CSV separados por ponto e vírgula,
  remove espaços e trata campos vazios.
- `test_project.py`: testes de leitura de CSV, cálculo e conversão de horários,
  distribuição nas filas e formatação da saída.
- `dados/03_triagem_upa/chegadas_ficticio.csv`: contém 140 chegadas fictícias
  de um dia, com horário, senha e classificação. Não inclui nomes nem queixas
  clínicas.
- `dados/03_triagem_upa/tempos_maximos.csv`: contém as categorias e os tempos
  máximos de espera informados pela fonte do tema. São dados apresentados como
  reais no material fornecido para o projeto; não são registros de pacientes.
- `dados/03_triagem_upa/LEIA-ME.txt`: descreve o tema, a origem dos dados e a
  sugestão de uso de filas.
- `LEIA-ME_GERAL.txt`: explica a organização geral dos temas e arquivos de
  dados fornecidos para o projeto.
- `requirements.txt`: registra as dependências declaradas para o projeto.

Os dados de chegada são fictícios. Os tempos por classificação são os dados
de referência do tema, cuja fonte e contexto estão descritos em
`dados/03_triagem_upa/LEIA-ME.txt`.

### Decisões de projeto
Foi escolhida uma fila FIFO (`deque`) para cada classificação, em vez de uma
pilha. Uma fila permite retirar primeiro quem chegou há mais tempo dentro da
mesma categoria; uma pilha atenderia primeiro a chegada mais recente. A função
`enfileirar` distribui os registros pelas quatro filas, e `popleft()` remove
da frente a pessoa atendida.

A prioridade entre categorias é Emergência, Urgência, Pouco urgente e Não
urgente. A simulação percorre os horários de `00:00` a `23:50` em intervalos
de 10 minutos e atende no máximo uma pessoa por intervalo. Os limites usados
para sinalizar atraso são 0, 60, 120 e 240 minutos, respectivamente, conforme
`tempos_maximos.csv`.

Os horários são discretos: uma chegada pode aguardar até o próximo intervalo
simulado para ser considerada. O programa não estima duração de consulta nem
simula a disponibilidade de equipes.


### Diagrama
![Diagrama do sistema de triagem da UPA](diagrama_Triagem_Upa.png)


### Planejado × realizado
- **Bom — realizado:** leitura dos dados, separação em filas por classificação,
  atendimento com prioridade entre categorias e impressão de uma tabela com
  horários e situação de espera.
- **Melhor — parcialmente realizado:** foram criados testes para funções de
  leitura, conversão, enfileiramento e formatação. A simulação ainda não tem
  testes de ponta a ponta que verifiquem toda a sequência de atendimentos.
- **Ótimo — não realizado:** integração com dados operacionais atualizados,
  interface interativa e modelagem de duração de consultas e capacidade de
  atendimento. Esses itens estão fora do escopo atual e exigiriam validação
  adequada; o programa não deve ser usado para orientar atendimento real.




### Declaração de uso de IA
Foi utilizada a ferramenta ChatGPT, entre 09/12 e 10/12/2026, exclusivamente
para sugerir casos de teste para as funções já escritas. O código foi escrito,
revisado e testado por nós, e assumimos total responsabilidade pelo seu conteúdo." 
