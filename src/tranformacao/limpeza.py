#%%
import unicodedata
import pandas as pd

# %%
COLUNAS_NUMERICAS = [
    "numero_de_postos_pesquisados",
    "preco_medio_revenda",
    "desvio_padrao_revenda",
    "preco_minimo_revenda",
    "preco_maximo_revenda",
    "margem_media_revenda",
    "coef_de_variacao_revenda",
    "preco_medio_distribuicao",
    "desvio_padrao_distribuicao",
    "preco_minimo_distribuicao",
    "preco_maximo_distribuicao",
    "coef_de_variacao_distribuicao",
]

COLUNAS_TEXTO = ["regiao", "estado", "produto", "unidade_de_medida"]

# %%
MAPA_UNID = {
    'R$/13Kg': 'R$/13kg',
    'R$/m³': 'R$/m3',
}
# %%
def ler_planilha_anp(caminho):
    df_cru = pd.read_excel(caminho, header=None)

    linhas_cabecalho = df_cru.index[df_cru[0] == 'DATA INICIAL']
    if len(linhas_cabecalho) == 0:
        raise ValueError("Cabeçalho 'DATA INICIAL' não encontrado na planilha")

    linha = linhas_cabecalho[0]
    df = df_cru.iloc[linha + 1:].copy()
    df.columns = df_cru.iloc[linha]
    df.columns.name =  None
    return df.reset_index(drop=True)

    
# %%
def padronizar_nome(nome):
    sem_acento = (
        unicodedata.normalize('NFKD', str(nome))
        .encode('ascii', 'ignore')
        .decode('ascii')
    )
    return sem_acento.strip().lower().replace(' ', '_')

def padronizar_colunas(df):
    df = df.copy()
    df.columns = [padronizar_nome(coluna) for coluna in df.columns]
    return df


# %%
def converter_tipos(df):
    df = df.copy()
    df = df.replace('-', pd.NA)

    for coluna in ['data_inicial', 'data_final']:
        df[coluna] = pd.to_datetime(df[coluna]).dt.normalize()

    for coluna in COLUNAS_NUMERICAS:
        df[coluna] = pd.to_numeric(df[coluna], errors='raise')

    df['numero_de_postos_pesquisados'] = (
        df['numero_de_postos_pesquisados'].astype('Int64')
    )
    return df

#%%
def limpar_textos(df):
    df = df.copy()
    for coluna in COLUNAS_TEXTO:
        df[coluna] = df[coluna].astype('string').str.strip()

    df['unidade_de_medida'] = df['unidade_de_medida'].replace(MAPA_UNID)
    return df


# %%
