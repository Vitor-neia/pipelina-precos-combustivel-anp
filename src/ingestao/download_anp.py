#%%
import hashlib
from datetime import datetime

import requests

from src import config
from src.ingestao.controle import buscar_ultimo_hash, registrar_execucao
from src.log import criar_logger
# %%
logger = criar_logger('ingestao')

CABECALHOS = {'User-Agent': 'Mozilla/5.0'}

def baixar_conteudo():
    resposta =  requests.get(
    config.URL_ANP_SEMANAL_ESTADOS,
    headers=CABECALHOS,
    timeout=60,
)
    resposta.raise_for_status()

    conteudo = resposta.content
    if not conteudo.startswith(b'PK'):
        raise ValueError('O conteúdo baixado não é um arquivo .xlsx válido')
    return conteudo

def calcular_hash(conteudo):
    return hashlib.sha256(conteudo).hexdigest()

def salvar_arquivo(conteudo):
    config.PASTA_BRONZE.mkdir(parents=True, exist_ok=True)
    nome_arquivo= f'semanal_estados_{datetime.now():%Y-%m-%d_%H%M%S}.xlsx'
    destino = config.PASTA_BRONZE /  nome_arquivo
    destino.write_bytes(conteudo)
    return destino

def executar_ingestao():
    inicio = datetime.now()
    logger.info('Iniciando ingestão da ANP')

    try:
        conteudo = baixar_conteudo()
        hash_atual = calcular_hash(conteudo)
        logger.info('Download concluído (%d bytes)', len(conteudo))

        if hash_atual == buscar_ultimo_hash():
            logger.info('Arquivo idêntico ao da última carga. Nada novo para salvar.')
            registrar_execucao(
                iniciado_em=inicio,
                status='SEM_ALTERACAO',
                hash_sha256=hash_atual,
                tamanho_bytes=len(conteudo),
            )
            return None
        
        destino = salvar_arquivo(conteudo)
        registrar_execucao(
            iniciado_em=inicio,
            status='SUCESSO',
            nome_arquivo=destino.name,
            hash_sha256=hash_atual,
            tamanho_bytes=len(conteudo),
        )
        logger.info('Arquivo novo salvo em %s', destino.name)
        return destino
    except Exception as erro:
        logger.exception('Falha na ingestão')
        try:
            registrar_execucao(
                iniciado_em=inicio,
                status='FALHA',
                mensagem_erro=str(erro)[:1000],
            )
        except Exception:
            # Sem banco, a falha fica só no log; o erro original segue no raise abaixo
            logger.exception('Não foi possível registrar a falha no banco')
        raise
if __name__ == '__main__':
    executar_ingestao()
# %%
