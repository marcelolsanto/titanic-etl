# src/load.py
import pandas as pd
import sqlite3
from sqlite3 import Connection
import logging

logger = logging.getLogger(__name__)

def carregar_dados(df: pd.DataFrame, caminho_banco: str, nome_tabela: str):
    """
    Função para carregar um DataFrame em um banco de dados SQLite.
    """
    logger.info("Iniciando o carregamento dos dados para o banco: %s", caminho_banco)
    
    conexao: Connection = sqlite3.connect(caminho_banco)
    
    # Usar a função to_sql do pandas para carregar os dados
    # if_exists='replace' significa que se a tabela já existir, ela será substituída
    df.to_sql(nome_tabela, conexao, if_exists='replace', index=False)
    
    conexao.close()
    
    logger.info("Dados carregados com sucesso na tabela '%s'.", nome_tabela)