# Problemas Encontrados e Decisões Tomadas

Registro das inconsistências encontradas na exploração (notebooks/01_exploracao.ipynb)
e de como o pipeline trata cada uma.

| ID | Problema | Camada | Status |
|---|---|---|---|
| P01 | Cabeçalho não está na primeira linha | Bronze → Silver | Decidido |
| P02 | Valores ausentes representados por '-' | Silver | Decidido |
| ... |

---

## P01 – Cabeçalho não está na primeira linha
**Evidência:** As linhas 0–16 têm título do relatório e observações da ANP. O cabeçalho real está na linha 17.
**Impacto:** Com `read_excel` padrão, as colunas e os tipos saem errados.
**Decisão:** Detectar automaticamente a linha que contém "DATA INICIAL" em vez de fixar `header=17`.
**Alternativa descartada:** `header=17` fixo. Quebra se a ANP mudar o layout do arquivo.

## P02 – Ausentes representados por '-'
**Evidência:** 0 nulos, mas 354.566 células com '-' em 6 colunas (margem e distribuição).
**Impacto:** Essas colunas são lidas como texto e não dá para calcular nada com elas.
**Decisão:** Na Silver, trocar '-' por NULL e depois converter para numérico.
**Alternativa descartada:** Preencher com 0. Distorce médias e margens.

## P03 – Unidades de medida duplicadas
**Evidência:** 5 valores distintos, mas só 3 unidades reais (R$/m3 e R$/m^3 são a mesma).
**Decisão:** Padronizar na Silver com um mapa de/para.

## P04 – Semanas faltantes na série
**Evidência:** 10 semanas ausentes: 16/08/2015 (fim de contrato) e 9 semanas entre ago e out de 2020 (pesquisa suspensa).
**Decisão:** Não preencher nem interpolar. São lacunas oficiais documentadas pela ANP.
**Alternativa descartada:** Interpolação. Criaria preços que nunca foram medidos.

## P05 – Nem toda semana tem todos os estados e produtos
**Evidência:** 141 a 181 linhas por semana (o máximo teórico é 189). GASOLINA ADITIVADA só existe desde 18/10/2020. O Acre não tem GNV.
**Decisão:** Tratar como "produto não pesquisado", não como erro. Não gerar linhas vazias.

## P06 – Valores extremos (2020, 2022)
**Evidência:** Queda em 2020 (pandemia) e pico em meados de 2022 (cerca de R$ 7,40 no PR).
**Decisão:** Manter. São eventos reais, não outliers.

## P07 – Amostragem alternada em 2017 (Grupos A/B)
**Evidência:** Observação da ANP: entre 30/7/17 e 30/12/17, municípios alternados a cada semana.
**Decisão:** Manter os dados e documentar que, nesse período, comparar semanas seguidas exige cuidado.

## P08 – Nomes de colunas com acento e espaços
**Decisão:** Renomear para snake_case sem acento na Silver (ver dicionário de dados).

## P09 - A URL da ANP é fixa e o arquivo é substituído a cada semana com o histórico completo
**Decisão** Baixar sempre do mesmo endereço, salvar com a data do downlooad no nome e usar hash para detectar se o conteúdo mudou.