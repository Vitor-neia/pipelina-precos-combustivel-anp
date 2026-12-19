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
| UNIDADE DE MEDIDA | unidade | text | – | Unidade do preço | Padronizada na Silver: R$/13Kg → R$/13kg e R$/m³ → R$/m3. Ver domínio abaixo |
| PREÇO MÉDIO REVENDA | preco_medio_revenda | numeric(10,3) | R$/unidade | Preço médio ao consumidor | > 0. min ≤ médio ≤ máx |
| DESVIO PADRÃO REVENDA | desvio_padrao_revenda | numeric(10,3) | R$/unidade | Dispersão dos preços de revenda na amostra | ≥ 0 |
| PREÇO MÍNIMO REVENDA | preco_minimo_revenda | numeric(10,3) | R$/unidade | Menor preço ao consumidor na amostra | > 0. ≤ preço médio |
| PREÇO MÁXIMO REVENDA | preco_maximo_revenda | numeric(10,3) | R$/unidade | Maior preço ao consumidor na amostra | > 0. ≥ preço médio |
| MARGEM MÉDIA REVENDA | margem_media_revenda | numeric(10,3) | R$/unidade | Preço médio de revenda − preço médio de distribuição | '-' → NULL (59.111 linhas). Em 20 delas há preço de distribuição, mas ele é maior que o de revenda: a ANP não publica margem negativa |
| COEF DE VARIAÇÃO REVENDA | coef_variacao_revenda | numeric(10,3) | – | Desvio padrão ÷ preço médio de revenda | ≥ 0. Proporção, não percentual (0,05 = 5%) |
| PREÇO MÉDIO DISTRIBUIÇÃO | preco_medio_distribuicao | numeric(10,3) | R$/unidade | Preço médio pago pelo posto à distribuidora | '-' → NULL (59.091 linhas). Última semana com dados: 16/08/2020 |
| DESVIO PADRÃO DISTRIBUIÇÃO | desvio_padrao_distribuicao | numeric(10,3) | R$/unidade | Dispersão dos preços de distribuição na amostra | ≥ 0. '-' → NULL, nas mesmas condições do preço médio |
| PREÇO MÍNIMO DISTRIBUIÇÃO | preco_minimo_distribuicao | numeric(10,4) | R$/unidade | Menor preço de distribuição na amostra | 4 casas decimais na origem. '-' → NULL |
| PREÇO MÁXIMO DISTRIBUIÇÃO | preco_maximo_distribuicao | numeric(10,4) | R$/unidade | Maior preço de distribuição na amostra | 4 casas decimais na origem. '-' → NULL |
| COEF DE VARIAÇÃO DISTRIBUIÇÃO | coef_variacao_distribuicao | numeric(10,3) | – | Desvio padrão ÷ preço médio de distribuição | ≥ 0. Proporção, não percentual. '-' → NULL |

**Chave única:** data_inicial + estado + produto

## Valores de domínio
### PRODUTO
| Valor | Unidade | Disponível desde |
|---|---|---|
| GASOLINA COMUM | R$/l | 30/12/2012 |
| GLP | R$/13kg (botijão) | 30/12/2012 |
| GNV | R$/m3 | 30/12/2012 |
| ETANOL HIDRATADO | R$/l | 30/12/2012 |
| OLEO DIESEL | R$/l | 30/12/2012 |
| OLEO DIESEL S10 | R$/l | 30/12/2012 |
| GASOLINA ADITIVADA | R$/l | 18/10/2020 |

### UNIDADE DE MEDIDA
| Valor na origem | Valor na Silver | Semanas (data inicial) |
|---|---|---|
| R$/l | R$/l | Toda a série |
| R$/13Kg | R$/13kg | Até 26/07/2020 |
| R$/13kg | R$/13kg | Desde 02/08/2020 |
| R$/m3 | R$/m3 | Até 26/07/2020 |
| R$/m³ | R$/m3 | Desde 02/08/2020 |
