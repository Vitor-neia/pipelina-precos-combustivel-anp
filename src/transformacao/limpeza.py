#%%
import unicodedata
import pandas as pd

# %%
CHAVE = ["data_inicial", "estado", "produto"]

PERIODOS_ATIPICOS = [
    ("2017-07-30", "2017-12-30", "Amostra alternada entre Grupos A e B"),
    ("2018-05-27", "2018-06-02", "Greve dos caminhoneiros"),
]

SEMANAS_SEM_PESQUISA_ANP = {
    "2015-08-16": "Fim de contrato da pesquisa (informado pela ANP)",
    **{
        semana.strftime("%Y-%m-%d"): "Sem pesquisa entre 18/08/2020 e 17/10/2020 (informado pela ANP)"
        for semana in pd.date_range("2020-08-23", "2020-10-11", freq="W-SUN")
    },
}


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
def adicionar_uf(df, caminho_ufs):
    ufs = pd.read_csv(caminho_ufs, dtype={'codigo_ibge': 'Int64'})

    df = df.merge(
        ufs,
        how='left',
        left_on='estado',
        right_on='estado_anp',
        validate='many_to_one'
    )

    sem_uf = df.loc[df['uf_sigla'].isna(), 'estado'].unique()
    if len(sem_uf) > 0:
        raise ValueError(f'Estado sem correspondência na tabela de UFs: {list(sem_uf)}')
    return df.drop(columns='estado_anp')

# %%
def adicionar_colunas_derivadas(df):
    df = df.copy()
    df['ano'] = df['data_inicial'].dt.year
    df['mes'] = df['data_inicial'].dt.month
    df['tem_distribuicao'] = df['preco_medio_distribuicao'].notna()

    df['semana_atipica'] = False
    df['motivo_atipico'] = pd.Series(pd.NA, index=df.index, dtype='string')

    for inicio, fim, motivo in PERIODOS_ATIPICOS:
        no_periodo = df['data_inicial'].between(inicio, fim)
        df.loc[no_periodo, 'semana_atipica'] = True
        df.loc[no_periodo, 'motivo_atipico'] = motivo

    return df
# %%
def remover_duplicatas(df):
    antes = len(df)
    df = df.drop_duplicates(subset=CHAVE, keep='last').reset_index(drop=True)
    return df, antes - len(df)

# %%
def identificar_semanas_faltantes(df):
    todas = pd.date_range(
        df['data_inicial'].min(),
        df['data_inicial'].max(),
        freq='W-SUN',
    )
    faltantes = todas[~todas.isin(df['data_inicial'].unique())]

    resultado = pd.DataFrame({'data_inicial': faltantes})
    resultado['justificativa'] = (
        resultado['data_inicial']
        .dt.strftime('%Y-%m-%d')
        .map(SEMANAS_SEM_PESQUISA_ANP)
        .fillna('Não informada pela ANP')
    
    )
    return resultado
# %%
