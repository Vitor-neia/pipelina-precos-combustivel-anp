#%%
from datetime import datetime
from sqlalchemy import text
from src import config
from src.banco import engine

# %%
FONTE = 'ANP - preços semanais por estado'

# %%
def buscar_ultimo_hash():
    consulta = text('''
    SELECT hash_sha256
    FROM controle.ingestao_execucoes
    WHERE status = 'SUCESSO'
      AND fonte = :fonte
    ORDER BY iniciado_em DESC
    LIMIT 1
    ''')
    with engine.connect() as conexao:
        return conexao.execute(consulta, {'fonte': FONTE}).scalar()


def registrar_execucao(
        iniciado_em,
        status,
        nome_arquivo=None,
        hash_sha256=None,
        tamanho_bytes=None,
        mensagem_erro=None,
):
    comando = text('''
    INSERT INTO controle.ingestao_execucoes
    (iniciado_em, finalizado_em, fonte, url, status,
    nome_arquivo, hash_sha256, tamanho_bytes, mensagem_erro)
    VALUES
    (:iniciado_em, :finalizado_em, :fonte, :url, :status,
    :nome_arquivo, :hash_sha256, :tamanho_bytes, :mensagem_erro)
    ''')

    parametros = {
        'iniciado_em': iniciado_em,
        'finalizado_em': datetime.now(),
        'fonte': FONTE,
        'url': config.URL_ANP_SEMANAL_ESTADOS,
        'status': status,
        'nome_arquivo': nome_arquivo,
        'hash_sha256': hash_sha256,
        'tamanho_bytes': tamanho_bytes,
        'mensagem_erro': mensagem_erro,
    }
    with engine.begin() as conexao:
        conexao.execute(comando, parametros)
# %%
