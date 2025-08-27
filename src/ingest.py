# src/ingest.py
import pandas as pd
import logging

logger = logging.getLogger(__name__)

def coletar_dados(caminho_do_arquivo: str) -> pd.DataFrame:
    """
    Função para coletar dados de um arquivo CSV.
    """
    logger.info("Iniciando a coleta de dados de: %s", caminho_do_arquivo)
    df = pd.read_csv(caminho_do_arquivo)
    logger.info("Coleta de dados concluída.")
    return df