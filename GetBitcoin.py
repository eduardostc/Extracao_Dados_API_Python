import pandas
import requests
from datetime import datetime
import pandas as pd

def get_bitcoin_df():
  url = "https://api.coinbase.com/v2/prices/spot"

  #requisição get para a API
  response = requests.get(url)
  # print(response.json())
  data = response.json()

  #Extrair os dados
  preco = float(data['data']['amount'])
  ativo = data['data']['base']
  moeda = data['data']['currency']
  horario_coleta = datetime.now()

  dataframe = pd.DataFrame([{
    'ativo': ativo,
    'moeda': moeda,
    'preco': preco,
    'horario_coleta': horario_coleta
  }])
  
  return dataframe
# print(dataframe)
# dataframe.to_csv('preco_bitcoin.csv', mode='a', header=False, index=False)
# dataframe.to_parquet('preco_bitcoin.parquet')