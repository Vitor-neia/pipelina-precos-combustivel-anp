#%%
from sqlalchemy import create_engine
from src import config

#%%
engine = create_engine(config.DB_URL)
# %%
