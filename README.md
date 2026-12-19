# pipeline-precos-combustivel-anp

Dados que coleta, trata e modela a série semanal de combustível por estado da ANP

## Por que Parquet na camada Silver

| Arquivo | Linhas | Colunas | Tamanho |
|---|---|---|---|
| Planilha original da ANP (Bronze, `.xlsx`) | 117.220 | 18 | 12,8 MB |
| `precos_semanais.parquet` (Silver) | 117.220 | 26 | 2,1 MB |

O Parquet ocupa cerca de 6 vezes menos espaço, mesmo com 8 colunas a mais, e preserva os tipos das colunas. Medição feita com o arquivo da ANP baixado em 18/12/2026.
