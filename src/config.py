#%%
from pathlib import Path
import os
from dotenv import load_dotenv
from sqlalchemy import URL
#%%
RAIZ_PROJETO = Path(__file__).resolve().parent.parent

# %%
load_dotenv(RAIZ_PROJETO / '.env')
# %%
PASTA_DADOS =  RAIZ_PROJETO / 'data'
PASTA_BRONZE = PASTA_DADOS / 'bronze'
PASTA_SILVER = PASTA_DADOS / 'silver'
PASTA_GOLD =  PASTA_DADOS / 'gold'
PASTA_REFERENCIA = PASTA_DADOS / 'referencia'
PASTA_LOGS = RAIZ_PROJETO / 'logs'
# %%
DB_USER = os.getenv('POSTGRES_USER')
DB_PASSWORD = os.getenv('POSTGRES_PASSWORD')
DB_NAME =  os.getenv('POSTGRES_DB')
DB_PORT = int(os.getenv('POSTGRES_PORT', '5433'))
DB_HOST = os.getenv('POSTGRES_HOST', 'localhost')
# %%
from sqlalchemy import URL
# %%
DB_URL = URL.create(
    drivername='postgresql+psycopg2',
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME

)
# %%
URL_ANP_SEMANAL_ESTADOS =  'https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/precos-revenda-e-de-distribuicao-combustiveis/shlp/semanal/semanal-estados-desde-2013.xlsx'
# %%
SCHEMA_STAGING = 'staging'
SCHEMA_GOLD = 'gold'
SCHEMA_CONTROLE = 'controle'

# %%
