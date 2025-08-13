from GetBitcoin import get_bitcoin_df
from GetCommodities import get_commodities_df
import os
import pandas as pd
import time

SLEEP_SECONDS = 60
CSV_PATH = 'cotacoes.csv'

if __name__ == "__main__":
  # se quiser garantir cabeçalhol na primeira execução, crie um arquivo vazio com header:
  if not os.path.exists(CSV_PATH):
    #escrever cabeçalho apenas uma vez
    cols = ["ativo", "preco", "moeda", "horario_coleta"]
    pd.DataFrame(columns=cols).to_csv(CSV_PATH, index=False)

  while True:
    #coleta
    df_btc = get_bitcoin_df()
    df_comm = get_commodities_df()

    #junta tudo
    df = pd.concat([df_btc, df_comm], ignore_index=True)
    #salva (append sem cabeçalho)
    df.to_csv(CSV_PATH, mode='a', header=False, index=False)
    #Espera proximo ciclo
    time.sleep(SLEEP_SECONDS)    
