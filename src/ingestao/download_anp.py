#%%
from datetime import date
import requests
from src import config
from src.log import criar_logger
# %%
logger =  criar_logger('ingestao')

CABECALHOS = {'User-Agent': 'Mozilla/5.0'}

def baixar_arquivo_anp():
    config.PASTA_BRONZE.mkdir(parents=True, exist_ok=True)

    nome_arquivo = f'semanal_estados_{date.today():%Y-%m-%d}.xlsx'
    destino = config.PASTA_BRONZE / nome_arquivo

    logger.info('Iniciando download da ANP')

    resposta =  requests.get(
        config.URL_ANP_SEMANAL_ESTADOS,
        headers=CABECALHOS,
        timeout=60,
    )
    resposta.raise_for_status()

    conteudo =  resposta.content
    if not conteudo.startswith(b'PK'):
        raise ValueError('O conteúdo baixo não é um arquivo .xlsx válido')

    destino.write_bytes(conteudo)
    logger.info('Arquivo salvo em %s (%d bytes)', destino.name, len(conteudo))
    return destino

if __name__ =='__main__':
    baixar_arquivo_anp()
    
    
