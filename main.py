import os
import requests
import pandas as pd
from sqlalchemy import create_engine
import logging
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s' )
logger = logging.getLogger(__name__)

# setando para que as colunas sejam visualizadas por inteiras
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
#-----


API_URL = 'https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL'

COLUMN_MAP = {
    "index": "par_moeda",
    "code": "moeda_origem",
    "codein": "moeda_destino",
    "name": "nome_par",
    "high": "preco_maximo",
    "low": "preco_minimo",
    "varBid": "variacao_nominal",
    "pctChange": "variacao_porcentagem",
    "bid": "preco_compra",
    "ask": "preco_venda",
    "timestamp": "timestamp_unix",
}

NUMERIC_COLUMNS = [
    "preco_maximo", "preco_minimo", "preco_compra",
    "preco_venda", "variacao_nominal", "variacao_porcentagem",
]

def extract() -> dict:
    logger.info("Buscando cotações na AwesomeAPI...")
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return response.json()


def transform(data: dict) -> pd.DataFrame:
    df = pd.DataFrame(data).T.reset_index()
    df = df.rename(columns = COLUMN_MAP)
    df[NUMERIC_COLUMNS] = df[NUMERIC_COLUMNS].astype("float")
    df["timestamp_unix"] = df["timestamp_unix"].astype("int")
    df["create_date"] = pd.to_datetime(df["create_date"], format="%Y-%m-%d %H:%M:%S")

    return df


def get_engine():
    user = os.environ["DB_USER"]
    password = os.environ["DB_PASSWORD"]
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5433")
    db_name = os.environ["DB_NAME"]
    return create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db_name}")

def load(df: pd.DataFrame, engine) -> None:
    df.to_sql(name="cotacoes", con=engine, if_exists='append', index=False)
    logger.info("%d linhas inseridas na tabela cotacoes", len(df))

def main():
    try:
        raw_data = extract()
        df = transform(raw_data)
        engine = get_engine()
        load(df,engine)
    except requests.RequestException as e:
        logger.error("%s erro ao buscar dados da API",e)
    except KeyError as e:
        logger.error("variavel de ambiente faltando %s", e)
    except Exception:
        logger.exception("Erro inesperado no pipeline")

if __name__ == "__main__":
    main()