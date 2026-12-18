#%%%
import logging
from src import config
# %%
def criar_logger(nome):
    config.PASTA_LOGS.mkdir(exist_ok=True)

    logger = logging.getLogger(nome)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    formato = logging.Formatter(
         "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    arquivo = logging.FileHandler(
        config.PASTA_LOGS / 'pipeline.log', encoding='utf-8' 
    )

    arquivo.setFormatter(formato)

    tela = logging.StreamHandler()
    tela.setFormatter(formato)

    logger.addHandler(arquivo)
    logger.addHandler(tela)
    return logger