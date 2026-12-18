# Dicionário de Dados

**Fonte:** ANP – Levantamento de Preços de Combustíveis, série semanal por estado
**Arquivo:** semanal_estados_desde_2013.xlsx (aba única, cabeçalho na linha 18)
**Granularidade:** 1 linha = 1 semana × 1 estado × 1 produto
**Período:** 30/12/2012 a 07/11/2026 · 116.337 linhas · 18 colunas

## Tabela: staging.precos_semanais_estado (Silver)

| Coluna original | Coluna Silver | Tipo | Unidade | Descrição | Regras / Observações |
|---|---|---|---|---|---|
| DATA INICIAL | data_inicial | date | – | Domingo de início da semana pesquisada | Sempre domingo (W-SUN). Nunca nula |
| DATA FINAL | data_final | date | – | Sábado de fim da semana | data_final = data_inicial + 6 dias |
| REGIÃO | regiao | text | – | Região do Brasil | 5 valores: NORTE, NORDESTE, SUDESTE, SUL, CENTRO OESTE |
| ESTADO | estado | text | – | Nome do estado, sem acento | 27 valores (26 UFs + DF) |
| PRODUTO | produto | text | – | Combustível pesquisado | 7 valores. GASOLINA ADITIVADA só a partir de 18/10/2020. GNV sem dados no Acre |
| NÚMERO DE POSTOS PESQUISADOS | num_postos | integer | postos | Quantidade de postos na amostra | > 0 |
| UNIDADE DE MEDIDA | unidade | text | – | Unidade do preço | Padronizada na Silver (ex.: R$/m3 e R$/m^3 viram uma só) |
| PREÇO MÉDIO REVENDA | preco_medio_revenda | numeric(10,3) | R$/unidade | Preço médio ao consumidor | > 0. min ≤ médio ≤ máx |
| MARGEM MÉDIA REVENDA | margem_media_revenda | numeric(10,3) | R$/unidade | Preço médio de revenda − preço médio de distribuição | Na origem é texto, com '-' para ausente → NULL |
| PREÇO MÉDIO DISTRIBUIÇÃO | preco_medio_distribuicao | numeric(10,3) | R$/unidade | Preço médio pago pelo posto à distribuidora | '-' → NULL (cerca de 59 mil linhas) |
| ... | ... | ... | ... | ... | ... |

## Valores de domínio
### PRODUTO
| Valor | Unidade | Disponível desde |
|---|---|---|
| GASOLINA COMUM | R$/l | 30/12/2012 |
| GLP | R$/13kg (botijão) | 30/12/2012 |
| GNV | R$/m3 | 30/12/2012 |
| ...