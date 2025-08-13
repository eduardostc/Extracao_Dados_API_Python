import time
import pandas as pd
from GetBitcoin import get_bitcoin_df
from GetCommodities import get_commodities_df
from sqlalchemy import create_engine

from dotenv import load_dotenv
import os
from GetPrices_csv import SLEEP_SECONDS

#carrega variáveis do .env
load_dotenv()

#Configuração do banco
DB_USER = os.getenv('user')
DB_PASSWORD = os.getenv('password')
DB_HOST = os.getenv("host")
DB_NAME = os.getenv('dbname')
DB_PORTA = os.getenv('port')

#Criar conexão com o banco
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
engine = create_engine(DATABASE_URL)
  
time.sleep(60) #Espera 1 minuto

if __name__ == "__main__":
  while True:
    #coleta
    df_btc = get_bitcoin_df()
    df_comm = get_commodities_df()

    #junta tudo
    df = pd.concat([df_btc, df_comm], ignore_index=True)

    #salva no bd
    df.to_sql("cotacoes", engine, if_exists="append", index=False)

    print ("Dados coletados e salvos no banco de dados!")

    #espera proximo ciclo
    time.sleep(SLEEP_SECONDS) #Espera 1 minuto